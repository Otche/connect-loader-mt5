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


def switch_TIMEFRAME(timeframe):
    """ 
    @description:
    @param log_level_str: 
    """
    switcher = {
        "TIMEFRAME_M1": mt5root.TIMEFRAME_M1,
        "TIMEFRAME_M2": mt5root.TIMEFRAME_M2,
        "TIMEFRAME_M3": mt5root.TIMEFRAME_M3,
        "TIMEFRAME_M4": mt5root.TIMEFRAME_M4,
        "TIMEFRAME_M5": mt5root.TIMEFRAME_M5,
        "TIMEFRAME_M6": mt5root.TIMEFRAME_M6,
        "TIMEFRAME_M10": mt5root.TIMEFRAME_M10,
        "TIMEFRAME_M12": mt5root.TIMEFRAME_M12,
        "TIMEFRAME_M15": mt5root.TIMEFRAME_M15,
        "TIMEFRAME_M20": mt5root.TIMEFRAME_M20,
        "TIMEFRAME_M30": mt5root.TIMEFRAME_M30,
        "TIMEFRAME_H1": mt5root.TIMEFRAME_H1,
        "TIMEFRAME_H2": mt5root.TIMEFRAME_H2,
        "TIMEFRAME_H4": mt5root.TIMEFRAME_H4,
        "TIMEFRAME_H3": mt5root.TIMEFRAME_H3,
        "TIMEFRAME_H6": mt5root.TIMEFRAME_H6,
        "TIMEFRAME_H8": mt5root.TIMEFRAME_H8,
        "TIMEFRAME_H12": mt5root.TIMEFRAME_H12,
        "TIMEFRAME_D1": mt5root.TIMEFRAME_H12,
        "TIMEFRAME_W1": mt5root.TIMEFRAME_H12,
        "TIMEFRAME_MN1": mt5root.TIMEFRAME_MN1
    }
    return switcher.get(timeframe, mt5root.TIMEFRAME_H1)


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
    
    MARKET = args["MARKET"]
    rates = mt5.copy_rates_range(MARKET, switch_TIMEFRAME(args["TIMEFRAME"]), from_date_time, to_datetime)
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