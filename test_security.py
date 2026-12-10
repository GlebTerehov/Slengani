import asyncio
import copy
import os
import unittest
from unittest.mock import patch
from payments import (validate_payment, grant_payment, payments_enabled,
                      create_yookassa_payment, fetch_yookassa_status, remember_payment)

PID = '12345678-1234-4321-aaaa-123456789abc'
USER = 123456
DATA = {'id': PID, 'status': 'succeeded', 'paid': True,
        'metadata': {'user_id': str(USER), 'item_key': 'key3'},
        'amount': {'value': '199.00', 'currency': 'RUB'}}

class FakeRedis:
    def __init__(self):
        self.values = {}
        self.calls = 0
    def mset(self, values): self.values.update(values)
    def get(self, key): return self.values.get(key)
    def eval(self, script, nkeys, *args):
        self.calls += 1
        return 'granted'

class SecurityTests(unittest.TestCase):
    def test_payment_validation(self):
        self.assertTrue(validate_payment(PID, USER, 'key3', DATA))
        for key, value in [('id','other'), ('paid',False), ('status','pending'),
                           ('metadata', {'user_id':'789','item_key':'key3'}),
                           ('metadata', {'user_id':str(USER),'item_key':'key1'}),
                           ('amount', {'value':'1.00','currency':'RUB'}),
                           ('amount', {'value':'199.00','currency':'USD'}),
                           ('amount', {'value':'NaN','currency':'RUB'})]:
            bad = copy.deepcopy(DATA); bad[key] = value
            self.assertFalse(validate_payment(PID, USER, 'key3', bad), key)
    def test_foreign_and_missing_payment(self):
        r = FakeRedis()
        self.assertEqual(grant_payment(r, PID, USER, DATA)[0], 'invalid')
        remember_payment(r, PID, USER, 'key3')
        self.assertEqual(grant_payment(r, PID, USER+1, DATA)[0], 'invalid')
        self.assertEqual(r.calls, 0)
        self.assertEqual(grant_payment(r, PID, USER, DATA), ('granted','key3'))
        self.assertEqual(r.calls, 1)
    def test_legacy_payment(self):
        r = FakeRedis()
        self.assertEqual(grant_payment(r, PID, USER+1, DATA, allow_legacy=True)[0], 'invalid')
        self.assertEqual(r.calls, 0)
        self.assertEqual(grant_payment(r, PID, USER, DATA, allow_legacy=True), ('granted','key3'))
        self.assertEqual(r.calls, 1)
        remember_payment(r, PID, USER+1, 'key3')
        self.assertEqual(grant_payment(r, PID, USER, DATA, allow_legacy=True)[0], 'invalid')
        self.assertEqual(r.calls, 1)

    def test_disabled_on_test(self):
        with patch.dict(os.environ, {'PAYMENTS_ENABLED':'true','YOOKASSA_SHOP_ID':'dummy','YOOKASSA_SECRET_KEY':'dummy'}, clear=True):
            self.assertFalse(payments_enabled(True))
            self.assertTrue(payments_enabled(False))
            with patch('payments.aiohttp.ClientSession', side_effect=AssertionError('network called')):
                self.assertEqual(asyncio.run(create_yookassa_payment(USER,'key3','dummy',True)), ('',''))
                self.assertEqual(asyncio.run(fetch_yookassa_status(PID,True)), {})
        with patch.dict(os.environ, {}, clear=True):
            self.assertFalse(payments_enabled(False))

if __name__ == '__main__':
    unittest.main()
