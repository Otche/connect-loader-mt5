import unittest
import sys
from log import Logging
from utilsBeforLog import getArgs,checkKey, ArgEntryExeption, DuplicateEntryException


class TestUtils(unittest.TestCase):
    def test_getArgs(self):
        args = getArgs( ['KEY1=VAL1', 'KEY2=VAL2', 'KEY3=VAL'])
        self.assertEqual(args['KEY1'], 'VAL1')
        self.assertEqual(args['KEY2'], 'VAL2')
        self.assertEqual(args['KEY3'], 'VAL')
        self.assertEqual(len(args), 3)

        with self.assertRaises(ArgEntryExeption) as cm:
            getArgs(['KEY1=VAL1=T', 'KEY2=VAL2'])
        self.assertEqual(str(cm.exception) ,str(ArgEntryExeption('KEY1=VAL1=T')))

        with self.assertRaises(DuplicateEntryException) as cm:
            getArgs(['KEY1=VAL1', 'KEY1=444'])
        self.assertEqual(str(cm.exception) ,str(DuplicateEntryException('KEY1')))
    

    def test_checkKey(self):
        args = getArgs( ['KEY1=VAL1', 'KEY2=VAL2', 'KEY3=VAL'])
        self.assertTrue(checkKey('KEY1', args))
        self.assertTrue(checkKey('KEY3', args))
        self.assertFalse(checkKey('KEY4', args))


    
        

       

class TestCheckKey(unittest.TestCase):
    def test_getArgs_sucess(self):
        args = ['KEY1=VAL1', 'KEY2=VAL2']
        args = getArgs(args)
        self.assertEqual(args['KEY1'], 'VAL1')
        self.assertEqual(args['KEY2'], 'VAL2')
        self.assertEqual(len(args), 2)
    
    def test_getArg_exception(self):
        with self.assertRaises(ArgEntryExeption) as cm:
            getArgs(['KEY1=VAL1=T', 'KEY2=VAL2'])
        self.assertEqual(str(cm.exception) ,str(ArgEntryExeption('KEY1=VAL1=T')))

        with self.assertRaises(DuplicateEntryException) as cm:
            getArgs(['KEY1=VAL1', 'KEY1=444'])
        self.assertEqual(str(cm.exception) ,str(DuplicateEntryException('KEY1')))


    


if __name__ == '__main__':

    unittest.main()