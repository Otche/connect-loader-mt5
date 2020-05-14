#!/usr/bin/python3
from os import environ
from datetime import datetime
from pytz import timezone
import sys
import re
from connectMT5 import connect, shutdown, getDataRangeMT5,  switch_TIMEFRAME
from utils import parseDatetimeStr, objToDatatime, getTimeframeIntervalUnit,buildRangePageIntervals, DEFAULT_TIMEZONE
from utilsBeforLog import  getArgs, checkKey
from log import Logging
import json


FROM_DATE_KEY = "FROM_DATE_TIME"
TO_DATE_KEY = "TO_DATE_TIME"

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


        TIMEZONE = args["TIMEZONE"] if(checkKey("TIMEZONE", args)) else DEFAULT_TIMEZONE

        logging.debug('Parsed program argument => {args} '.format(args=args))
        logging.debug('from datetime string => {date_time_str}'.format(date_time_str = args[FROM_DATE_KEY]))
        from_datetime_obj = parseDatetimeStr(args[FROM_DATE_KEY])
        logging.debug('from datetime obj =>  {from_datetime_obj}  '.format(from_datetime_obj=from_datetime_obj))
        from_datetime = objToDatatime(from_datetime_obj, TIMEZONE)
        logging.debug('from datetime =>  {from_datetime}  '.format(from_datetime=from_datetime))

        logging.debug('to datetime string => {date_time_str}'.format(date_time_str = args[TO_DATE_KEY]))
        to_datetime_obj = parseDatetimeStr(args[TO_DATE_KEY])
        logging.debug('Datetime object =>  {to_datetime_obj}  '.format(to_datetime_obj=to_datetime_obj))
        to_datetime = objToDatatime(to_datetime_obj, TIMEZONE)
        logging.debug('to datetime =>  {to_datetime}  '.format(to_datetime=to_datetime))

        logging.info(getTimeframeIntervalUnit(args["TIMEFRAME"]))
        iter = buildRangePageIntervals(from_datetime, to_datetime, 
            maxResultPageSize = 100 , timeframe= args["TIMEFRAME"],tz= DEFAULT_TIMEZONE )
        lst = list(iter)
        for index in range(0, len(lst)-1):
            _data = getDataRangeMT5(args["MARKET"], args["TIMEFRAME"], lst[index], lst[index+1])
            list_data = list(_data)
            print(json.dumps(list_data))
            
    except Exception as e:
        MSG_ERROR = "ERROR => {error}".format(error =e)
        logging.critical(str(MSG_ERROR))
        print(str(MSG_ERROR))
    finally:
        shutdown()