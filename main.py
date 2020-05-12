#!/usr/bin/python3
from os import environ
from datetime import datetime
from pytz import timezone
import sys
import re
from connectMT5 import connect, shutdown
from utils import parseDatetimeStr, objToDatatime
from utilsBeforLog import  getArgs
from log import Logging
import MetaTrader5._core as mt5
import MetaTrader5 as mt5root

FROM_DATE_KEY = "FROM_DATE_TIME"
TO_DATE_KEY = "TO_DATE_TIME"


def main(args):
    """
    @description:
    """
    logging = Logging.getLogging()
    logging.debug('Parsed program argument => {args} '.format(args=args))
    logging.debug('from datetime string => {date_time_str}'.format(date_time_str = args[FROM_DATE_KEY]))
    from_datetime_obj = parseDatetimeStr(args[FROM_DATE_KEY])
    logging.debug('from datetime obj =>  {from_datetime_obj}  '.format(from_datetime_obj=from_datetime_obj))
    from_date_time = objToDatatime(from_datetime_obj)
    logging.debug('from datetime =>  {from_date_time}  '.format(from_date_time=from_date_time))

    logging.debug('to datetime string => {date_time_str}'.format(date_time_str = args[TO_DATE_KEY]))
    to_datetime_obj = parseDatetimeStr(args[TO_DATE_KEY])
    logging.debug('Datetime object =>  {to_datetime_obj}  '.format(to_datetime_obj=to_datetime_obj))
    to_datetime = objToDatatime(to_datetime_obj)
    logging.debug('to datetime =>  {to_datetime}  '.format(to_datetime=to_datetime))
    #rates = mt5.copy_rates_from("GOLD.", mt5root.TIMEFRAME_M5, from_date_time, 10)
    rates = mt5.copy_rates_range("GOLD.", mt5root.TIMEFRAME_M5, from_date_time, to_datetime)
    logging.info(len(rates))
    for rate in rates:
        logging.info(rate)
        logging.info(datetime.fromtimestamp(rate[0]))

if __name__ == "__main__":
    try:
        logging = Logging.getLogging()
        logging.info('Program argument =>  {argv}  '.format(argv=sys.argv[1:]))
        args = getArgs(sys.argv[1:])
        HOST = args["HOST"]
        PORT = args["PORT"]
        COMPTE_ID = int(args["COMPTE_ID"])
        COMPTE_PSW = args["COMPTE_PSW"]
        BROCKER_SERVER = args["BROCKER_SERVER"]
        connect(HOST, PORT, COMPTE_ID, COMPTE_PSW, BROCKER_SERVER)
        main(args)
    except Exception as e:
        MSG_ERROR = "ERROR => {error}".format(error =e)
        logging.critical(str(MSG_ERROR))
        print(str(MSG_ERROR))
    finally:
        shutdown()