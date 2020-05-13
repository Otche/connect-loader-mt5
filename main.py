#!/usr/bin/python3
from os import environ
from datetime import datetime
from pytz import timezone
import sys
import re
from connectMT5 import connect, shutdown, getDataRangeMT5,  switch_TIMEFRAME
from utils import parseDatetimeStr, objToDatatime, DEFAULT_TIMEZONE
from utilsBeforLog import  getArgs, checkKey
from log import Logging


FROM_DATE_KEY = "FROM_DATE_TIME"
TO_DATE_KEY = "TO_DATE_TIME"
MINUTE =  60#1000 * 60
HOUR = MINUTE * 60
DAY = HOUR * 24
WEEK = DAY * 7
MONTH = DAY * 30


def getInterval_TIMEFRAME(timeframe):
    """ 
    @description:
    @param timeframe: 
    """
    logging = Logging.getLogging()
    logging.debug("\n")
    logging.debug("========== START getInterval_TIMEFRAME() ==========")
    logging.debug(timeframe)
    if(switch_TIMEFRAME(timeframe) == None):
        raise Exception("undifined timeframe ==> {timeframe}".format(timeframe =timeframe))
    
    timeframeType = timeframe.split('_')[1]
    logging.debug("timeframeType => {timeframeType} ".format(timeframeType = timeframeType))
    result = None
    if(timeframeType=='MN1'): 
        result = MONTH
    elif (timeframeType=='W1'): 
        result =  WEEK
    elif (timeframeType=='D1'):
        result = DAY 
    elif(timeframeType[0]=='H'):
        result = HOUR * int(timeframeType[1])
    elif(timeframeType[0]=='M'):
        result = MINUTE * int(timeframeType[1])
    logging.debug('result {result}'.format(result=result))
    logging.debug("========== END getDataRangeMT5() ==========\n")
    return result
   

def buildIntervals(from_datetime, to_datetime, timeframe, maxPageSize):


    pass    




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

        logging.info(getInterval_TIMEFRAME(args["TIMEFRAME"]))
        """ts = datetime.timestamp(from_datetime)
        ts+= getInterval_TIMEFRAME(args["TIMEFRAME"])
        dt_object = datetime.fromtimestamp(ts, tz=timezone("Etc/UTC"))
        logging.info("====>>>dt_object {dt_object} ".format(dt_object = dt_object))"""
        getDataRangeMT5(args["MARKET"], args["TIMEFRAME"], from_datetime, to_datetime)
    except Exception as e:
        MSG_ERROR = "ERROR => {error}".format(error =e)
        logging.critical(str(MSG_ERROR))
        print(str(MSG_ERROR))
    finally:
        shutdown()