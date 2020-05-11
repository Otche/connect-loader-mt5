import unittest
from Utils import getArgs 

class TestConnectLoaderMT5(unittest.TestCase):

    def test_getArgs_sucess(self):
        args = ['KEY1=VAL1', 'KEY2=VAL2']
        args = getArgs(args)
        self.assertEqual(args['KEY1'], 'VAL1')
        self.assertEqual(args['KEY2'], 'VAL2')
        self.assertEqual(len(args), 2)

       

    @unittest.expectedFailure
    def test_getArgs_fail_format(self):
         getArgs(['KEY2=VAL2=5'])
    


    def test_isupper(self):
        self.assertTrue('FOO'.isupper())
        self.assertFalse('Foo'.isupper())

    def test_split(self):
        s = 'hello world'
        self.assertEqual(s.split(), ['hello', 'world'])
        # check that s.split fails when the separator is not a string
        with self.assertRaises(TypeError):
            s.split(2)

if __name__ == '__main__':
    unittest.main()