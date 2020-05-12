#!/usr/bin/python3
from os import environ
from datetime import datetime
from pytz import timezone
import sys
import re
from log import Logging

class DatetimeStrFormatException(Exception):
    """
    """
    def __init__(self, date_time_str, errorType=None):
        if(errorType == None) :
            self.__ERROR_MSG = "Datetime string format error => {date_time_str}".format(date_time_str=date_time_str)
            Exception.__init__(self, self.__ERROR_MSG)    
        elif(errorType == "YEAR"):
            self.__ERROR_MSG = "YEAR must be in args keys in ==> {date_time_str}  ".format(date_time_str=date_time_str)
            Exception.__init__(self, self.__ERROR_MSG)    

    
def parseIntArg(args, arg_key, defaultVal=0):
    """
    @description:
    @param argv: 
    @param arg_key: 
    @param defaultVal: 
    """
    return int(args[arg_key]) if (arg_key in args and args[arg_key] != None ) else defaultVal


def parseDatetimeStr(date_time_str):
    """
    @description:
    @param dateArg: 
    """
    logging = Logging.getLogging()
    logging.debug("\n")
    logging.debug("========== START parseDateArg() ==========")
    END_FUNC_MSG = "========== END parseDateArg() ==========\n"
    
    rest={}
    datetime_str_format_error = DatetimeStrFormatException(date_time_str)
    logging.debug("strat parsing ...")
    datetime = date_time_str.split("|")

    if(len(datetime) != 1 and len(datetime) != 2 and len(datetime) != 3):
        raise datetime_str_format_error
    
    logging.debug("parse date ...")
    
    date = datetime[0].split("/")
    if(len(date) == 0) :
        raise DatetimeStrFormatException(date, "YEAR")
    
    if(len(date) > 3) :
        raise datetime_str_format_error
    
    try :
        rest['year'] = int(date[0])
    except Exception : 
        raise datetime_str_format_error
    
    if(len(date) != 3):
        raise datetime_str_format_error
    
    try :
        rest['month'] = int(date[1])
        rest['day'] = int(date[2])
        logging.debug("parse time ...")
    except Exception : 
        raise datetime_str_format_error
    
    if(len(datetime) == 1) :
        logging.debug(END_FUNC_MSG)
        return rest

    time = datetime[1].split(":")
    
    if(len(time) != 3):
        raise datetime_str_format_error
    
    try :
        rest['hour'] = int(time[0])
        rest['minute'] = int(time[1])
        rest['second'] = int(time[2])
    except Exception : 
        raise datetime_str_format_error
    
    if(len(datetime) == 2) :
        logging.debug(END_FUNC_MSG)
        return rest
    logging.debug("parse tz ...")

    rest['tz'] = datetime[2]
    logging.debug("parseDateArg() rest => {rest} ".format(rest = rest))
    logging.debug(END_FUNC_MSG)
    return rest


def objToDatatime(args):
    """
    @description:
    @param args: 
    """
    logging = Logging.getLogging()
    logging.debug("\n")
    logging.debug("========== START objToDatatime() ==========")
    year = parseIntArg(args, 'year')
    if(year == 0 ):
        raise DatetimeStrFormatException(args,'YEAR')
    month = parseIntArg(args, 'month', 1)
    day = parseIntArg(args, 'day', 1)
    hour = parseIntArg(args, 'hour')
    minute = parseIntArg(args, 'minute')
    second = parseIntArg(args, 'second')
    microsecond = parseIntArg(args, 'microsecond')
    tz= args['tz'] if ('tz' in args and args['tz'] != None ) else "Etc/UTC"
    logging.debug('INPUT DAE MENBERS ==> {year}/{month}/{day}-{hour}:{minute}:{second}:{microsecond}::{tz}'.format(
        year= year,
        month = month,
        day = day,
        hour = hour,
        minute = minute,
        second = second,
        microsecond = microsecond,
        tz = tz
    ))

    buildDataTime = datetime(
        year=year,
        month= month,
        day= day, 
        hour= hour,
        minute= minute,
        second= second,
        microsecond= microsecond,
        tzinfo=timezone(tz))
    
    logging.debug("Built datatime => {buildDataTime}".format(buildDataTime =buildDataTime))
    logging.debug("========== END objToDatatime() ==========\n")
    return buildDataTime

