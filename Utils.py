#!/usr/bin/python3
import MetaTrader5 as mt5root
import MetaTrader5._core as mt5
from os import environ
from datetime import datetime
from pytz import timezone
import sys
import re
import logging

FROM_DATE_KEY = "FROM_DATE_TIME"
TO_DATE_KEY = "TO_DATE_TIME"
LOG_FILE_PATH_KEY = "LOG_FILE_PATH"
LOG_LEVEL_KEY = "LOG_LEVEL"

""" 
@description:
@param argv: 
"""
def getArgs(argv):
    rest = {}
    for arg in argv:
        enty_arg = arg.split("=")
        if(len(enty_arg) != 2):
            raise "Arguments errors fromat ==> {enty_arg} must be KEY=VAL ".format(
                        enty_arg = enty_arg)
        elmtKey = enty_arg[0].strip()
        if(elmtKey in rest) :
            raise "Duplicate argument {elmtKey}".format(elmtKey == elmtKey)
        rest[elmtKey] = enty_arg[1].strip()
    return rest

""" 
@description:
@param logLevel: 
"""
def switchLogLevel(log_level_str):
    switcher = {
        "DEBUG": logging.DEBUG,
        "INFO": logging.INFO,
        "WARNING": logging.WARNING,
        "ERROR": logging.ERROR,
        "CRITICAL":  logging.CRITICAL,
    }
    return switcher.get(log_level_str, logging.DEBUG)

""" 
@description:
@param key: 
"""
def checkKey(key):
    return True if (key in args and args[key] != None ) else False

argv = sys.argv[1:]
args = getArgs(argv)

log_file_path = args[LOG_FILE_PATH_KEY] if (checkKey(LOG_FILE_PATH_KEY)) else "connect-loader-mt5.log"
log_level = args[LOG_LEVEL_KEY] if (checkKey(LOG_LEVEL_KEY)) else "INFO"

logging.basicConfig(
    filename=log_file_path,
    level=switchLogLevel(log_level),
    format='%(levelname)s:[%(asctime)s]: %(message)s', 
    datefmt='%m/%d/%Y-%I:%M:%S-%p')


""" 
@description:
@param HOST: 
@param PORT: 
@param COMPTE_ID: 
@param COMPTE_PSW: 
@param BROCKER_SERVER: 
"""
def connect(HOST, PORT, COMPTE_ID, COMPTE_PSW, BROCKER_SERVER):
    logging.debug("\n")
    logging.debug("========== START connect() ==========")
    if not mt5.initialize(login=COMPTE_ID, 
        server=BROCKER_SERVER,
        password=COMPTE_PSW) :
        quit()
        ERROR_MSG = "FAIL TO CONNECT INITIALIZE, ERROR CODE ==> "+mt5.last_error()
        logging.error(ERROR_MSG)
        raise ERROR_MSG
    logging.debug("========== END connect() ==========\n")
    logging.info("CONNECTION SUCCESS")
    return True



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


"""
@description:
"""
def main():
    logging.info('Program argument =>  {argv}  '.format(argv=argv))
    logging.debug('Parsed program argument => {args} '.format(args=args))
    print(mt5.account_info())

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
    """rates = mt5.copy_rates_from("GOLD.", mt5root.TIMEFRAME_M5, utc_from, 10)

    for rate in rates:
        print(rate)
        print(datetime.fromtimestamp(rate[0]))"""

if __name__ == "__main__":
    try:
        HOST = args["HOST"]
        PORT = args["PORT"]
        COMPTE_ID = int(args["COMPTE_ID"])
        COMPTE_PSW = args["COMPTE_PSW"]
        BROCKER_SERVER = args["BROCKER_SERVER"]
        connect(HOST, PORT, COMPTE_ID, COMPTE_PSW, BROCKER_SERVER)
        main()
    except Exception as e:
        MSG_ERROR = "ERROR => {error}".format(error =e)
        logging.critical(str(MSG_ERROR))
        print(str(MSG_ERROR))
    finally:
        mt5.shutdown()



