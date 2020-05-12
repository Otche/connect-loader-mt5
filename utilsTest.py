#!/usr/bin/python3
import unittest
import sys
from log import Logging
from utilsBeforLog import getArgs,checkKey, ArgEntryExeption, DuplicateEntryException
from utils import parseIntArg, objToDatatime, parseDatetimeStr, DatetimeStrFormatException
from datetime import datetime
from pytz import timezone

class TestUtils(unittest.TestCase):
    def test_getArgs(self):
        args = getArgs( ['KEY1=VAL1', 'KEY2=VAL2', 'KEY3=VAL'])
        self.assertEqual(args['KEY1'], 'VAL1')
        self.assertEqual(args['KEY2'], 'VAL2')
        self.assertEqual(args['KEY3'], 'VAL')
        self.assertEqual(len(args), 3)

        with self.assertRaises(ArgEntryExeption) as expt:
            getArgs(['KEY1=VAL1=T', 'KEY2=VAL2'])
        self.assertEqual(str(expt.exception) ,str(ArgEntryExeption('KEY1=VAL1=T')))

        with self.assertRaises(DuplicateEntryException) as expt:
            getArgs(['KEY1=VAL1', 'KEY1=444'])
        self.assertEqual(str(expt.exception) ,str(DuplicateEntryException('KEY1')))
    

    def test_checkKey(self):
        args = getArgs( ['KEY1=VAL1', 'KEY2=VAL2', 'KEY3=VAL'])
        self.assertTrue(checkKey('KEY1', args))
        self.assertTrue(checkKey('KEY3', args))
        self.assertFalse(checkKey('KEY4', args))

    
    def test_parseIntArg(self):
        args = getArgs( ['KEY1=  5'])
        self.assertEqual(parseIntArg(args, 'KEY1'), 5)
        self.assertEqual(parseIntArg(args, 'KEY1',6), 5)
        self.assertEqual(parseIntArg(args, 'KEY2'), 0)
        self.assertEqual(parseIntArg(args, 'KEY2', 6), 6)

    
    def test_parseDatetimeStr(self):
        datetimeObj = parseDatetimeStr("2020/01/4")
        self.assertEqual(datetimeObj['year'], 2020)
        self.assertEqual(datetimeObj['month'], 1)
        self.assertEqual(datetimeObj['day'], 4)

        with self.assertRaises(DatetimeStrFormatException) as expt:
            parseDatetimeStr("2020")
        self.assertEqual(str(expt.exception) ,str(DatetimeStrFormatException('2020')))

        datetimeObj = parseDatetimeStr("2020/01/4|10:11:12|Etc/UTC")
        self.assertEqual(datetimeObj['year'], 2020)
        self.assertEqual(datetimeObj['month'], 1)
        self.assertEqual(datetimeObj['day'], 4)
        self.assertEqual(datetimeObj['hour'], 10)
        self.assertEqual(datetimeObj['minute'], 11)
        self.assertEqual(datetimeObj['second'], 12)
        self.assertEqual(datetimeObj['tz'], "Etc/UTC")

    def test_objToDatatime(self):
        dt = objToDatatime(parseDatetimeStr("2020/01/4|10:11:12|Etc/UTC"))
        local_datetime = datetime(year = 2020, month= 1, day= 4 , hour=10 , minute = 11, second = 12,  tzinfo=timezone("Etc/UTC"))
        self.assertEqual(str(dt), str(local_datetime))



if __name__ == '__main__':

    unittest.main()