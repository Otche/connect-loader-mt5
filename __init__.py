#!/usr/bin/python3
import MetaTrader5 as mt5root
import MetaTrader5._core as mt5
from os import environ
from datetime import datetime
from pytz import timezone
import sys
import re
import logging

YEAR_KEY = "YEAR"
MONTH_KEY="MONTH"
DAY_KEY="DAY"
HOUR_KEY="HOUR"
MINUTE_KEY="MINUTE"
SECOND_KEY="SECONDE"
MICROSECOND_KEY="MICRO_SECOND"
TIME_ZONE_KEY = "TIMZ_ZONE"
LOG_FILE_PATH_KEY = "LOG_FILE_PATH"
LOG_LEVEL_KEY = "LOG_LEVEL"

""" 
@description:
@param argv: 
"""
def getArgs(argv):
    rest = {}
    for arg in argv:
        entryArg = arg.split("=")
        if(len(entryArg) != 2):
            raise "arguments errors"
        rest[entryArg[0].strip()] = entryArg[1].strip()
    return rest

""" 
@description:
@param logLevel: 
"""
def switchLogLevel(logLevel):
    switcher = {
        "DEBUG": logging.DEBUG,
        "INFO": logging.INFO,
        "WARNING": logging.WARNING,
        "ERROR": logging.ERROR,
        "CRITICAL":  logging.CRITICAL,
    }
    return switcher.get(logLevel, logging.DEBUG)


argv = sys.argv[1:]
args = getArgs(argv)

logFilePath = args[LOG_FILE_PATH_KEY] if (LOG_FILE_PATH_KEY in args and args[LOG_FILE_PATH_KEY] != None ) else "connect-loader-mt5.log"
logLevel = args[LOG_LEVEL_KEY] if (LOG_LEVEL_KEY in args and args[LOG_LEVEL_KEY] != None ) else "INFO"

logging.basicConfig(
    filename=logFilePath,
    level=switchLogLevel(logLevel),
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
    logging.debug("========== START connect() ==========")
    if not mt5.initialize(login=COMPTE_ID, 
        server=BROCKER_SERVER,
        password=COMPTE_PSW) :
        quit()
        ERROR_MSG = "FAIL TO CONNECT INITIALIZE, ERROR CODE ==> "+mt5.last_error()
        logging.error(ERROR_MSG)
        raise ERROR_MSG
    logging.debug("========== END connect() ==========")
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
@param args: 
"""
def getDatatimeInArgs(args):
    logging.debug("========== START getDatatimeInArgs() ==========")
    year = parseIntArg(args, YEAR_KEY, 0)
    if(year == 0 ):
        ERROR_MSG = "YEAR must be in args keys in ==> {args}  ".format(args=args)
        logging.critical(ERROR_MSG)
        raise ERROR_MSG
    month = parseIntArg(args, MONTH_KEY, 1)
    day = parseIntArg(args, DAY_KEY, 1)
    hour = parseIntArg(args, HOUR_KEY, 0)
    minute = parseIntArg(args, MINUTE_KEY, 0)
    second = parseIntArg(args, SECOND_KEY, 0)
    microsecond = parseIntArg(args, MICROSECOND_KEY, 0)
    tz= args[TIME_ZONE_KEY] if (TIME_ZONE_KEY in args and args[TIME_ZONE_KEY] != None ) else "Etc/UTC"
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
    logging.debug("========== END connect() ==========+++")
    return buildDataTime


def main():
    logging.info('++Program argument =>  {argv}  '.format(argv=argv))
    logging.debug('Parsed program argument => {args} '.format(args=args))
    print(mt5.account_info())
    utc_from=getDatatimeInArgs(args)
    rates = mt5.copy_rates_from("GOLD.", mt5root.TIMEFRAME_M5, utc_from, 10)

    for rate in rates:
        print(rate)
        print(datetime.fromtimestamp(rate[0]))


try:
    HOST = args["HOST"]
    PORT = args["PORT"]
    COMPTE_ID = int(args["COMPTE_ID"])
    COMPTE_PSW = args["COMPTE_PSW"]
    BROCKER_SERVER = args["BROCKER_SERVER"]
    connect(HOST, PORT, COMPTE_ID, COMPTE_PSW, BROCKER_SERVER)
    main()
except ValueError:
    MSG_ERROR = "ERROR => {error}".format(error =ValueError)
    logging.critical(MSG_ERROR)
    print(MSG_ERROR)
finally:
    mt5.shutdown()



