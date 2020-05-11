#!/usr/bin/python3

from os import environ
from datetime import datetime
from pytz import timezone
import sys
import re
from log import Logging
from connectMT5 import connect, shutdown

FROM_DATE_KEY = "FROM_DATE_TIME"
TO_DATE_KEY = "TO_DATE_TIME"



def getArgs(argv):
    """ 
    @description:
    @param argv: 
    """
    logging = Logging.getLogging()
    logging.debug("\n")
    logging.debug("========== START getArgs() ==========")
    rest = {}
    for arg in argv:
        enty_arg = arg.split("=")
        if(len(enty_arg) != 2):
            ERROR_MSG = "Arguments errors fromat ==> {enty_arg} must be KEY=VAL ".format(
                        enty_arg = enty_arg)
            logging.error(ERROR_MSG)
            raise ERROR_MSG
                        
        elmtKey = enty_arg[0].strip()
        if(elmtKey in rest) :
            ERROR_MSG = "Duplicate argument {elmtKey}".format(elmtKey == elmtKey)
            logging.error(ERROR_MSG)
            raise ERROR_MSG
        rest[elmtKey] = enty_arg[1].strip()
    logging.debug("========== END getArgs() ==========\n")
    return rest


def checkKey(key, args):
    """ 
    @description:
    @param argv: 
    """
    return True if (key in args and args[key] != None ) else False



"""
@description:
@param argv: 
@param arg_key: 
@param defaultVal: 
"""
def parseIntArg(args, arg_key, defaultVal):
    return int(args[arg_key]) if (arg_key in args and args[arg_key] != None ) else defaultVal

"""
@description:
@param dateArg: 
"""
def parseDatetimeStr(date_time_str):
    logging = Logging.getLogging()
    logging.debug("\n")
    logging.debug("========== START parseDateArg() ==========")
    END_FUNC_MSG = "========== END parseDateArg() ==========\n"
    rest={}
    ERROR_MSG = "Datetimz string format error => {date_time_str}  ".format(date_time_str=date_time_str)
    logging.debug("strat parsing ...")
    datetime = date_time_str.split("|")
    if(len(datetime) != 1 and len(datetime) != 2 and len(datetime) != 3):
        logging.critical(ERROR_MSG)
        raise ERROR_MSG
    logging.debug("parse date ...")
    date = datetime[0].split("/")
    if(len(date) == 0) :
        YEAR_ERROR_MSG = "YEAR must be in args keys in ==> {date_time_str}  ".format(date_time_str=date_time_str)
        logging.critical(YEAR_ERROR_MSG)
        raise ERROR_MSG
    
    if(len(date) > 3) :
        logging.critical(ERROR_MSG)
        raise ERROR_MSG
    rest['year'] = int(date[0])
    
    if(len(date) != 3):
        logging.critical(ERROR_MSG)
        raise ERROR_MSG
    rest['month'] = int(date[1])
    rest['day'] = int(date[2])
    logging.debug("parse time ...")
    if(len(datetime) == 1) :
        logging.debug(END_FUNC_MSG)
        return rest

    time = datetime[1].split(":")
    if(len(time) != 3):
        logging.critical(ERROR_MSG)
        raise ERROR_MSG
    
    rest['hour'] = int(time[0])
    rest['minute'] = int(time[1])
    rest['second'] = int(time[2])
    
    if(len(datetime) == 2) :
        logging.debug(END_FUNC_MSG)
        return rest
    logging.debug("parse tz ...")

    rest['tz'] = datetime[2]
    logging.debug("parseDateArg() rest => {rest} ".format(rest = rest))
    logging.debug(END_FUNC_MSG)
    return rest

"""
@description:
@param args: 
"""
def objToDatatime(args):
    logging = Logging.getLogging()
    logging.debug("\n")
    logging.debug("========== START objToDatatime() ==========")
    year = parseIntArg(args, 'year', 0)
    if(year == 0 ):
        ERROR_MSG = "YEAR must be in args keys in ==> {args}  ".format(args=args)
        logging.critical(ERROR_MSG)
        raise ERROR_MSG
    month = parseIntArg(args, 'month', 1)
    day = parseIntArg(args, 'day', 1)
    hour = parseIntArg(args, 'hour', 0)
    minute = parseIntArg(args, 'minute', 0)
    second = parseIntArg(args, 'second', 0)
    microsecond = parseIntArg(args, 'microsecond', 0)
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

