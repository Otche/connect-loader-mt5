#!/usr/bin/python3
import MetaTrader5._core as mt5
import MetaTrader5 as mt5root
from datetime import datetime
from log import Logging


minute = 1000 * 60
hour = minute * 60
day = hour * 24
week = day * 7
month = day * 30

def connect(HOST, PORT, COMPTE_ID, COMPTE_PSW, BROCKER_SERVER):
    """ @description:
    @param HOST: 
    @param PORT: 
    @param COMPTE_ID: 
    @param COMPTE_PSW: 
    @param BROCKER_SERVER: 
    """
    logging = Logging.getLogging()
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
    logging.info(mt5.account_info())
    return mt5

def shutdown() :
    """ @description:
    """
    logging = Logging.getLogging()
    logging.debug("\n")
    logging.debug("========== START shutdown() ==========")
    logging = Logging.getLogging()
    mt5.shutdown()
    logging.info("SHUT DOWN MT5 SUCCESS")
    logging.debug("========== END shutdown() ==========\n")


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
    return switcher.get(timeframe)


def getInterval_TIMEFRAME(timeframe):
    """ 
    @description:
    @param timeframe: 
    """
    logging = Logging.getLogging()
    logging.debug("\n")
    logging.debug("========== START getInterval_TIMEFRAME() ==========")
    logging.debug(timeframe)
    logging.debug(switch_TIMEFRAME(timeframe))
    if(switch_TIMEFRAME(timeframe) == None):
        raise Exception("undifined timeframe ==> {timeframe}".format(timeframe =timeframe))
    
    timeframeType = timeframe.split('_')[1]
    logging.debug("timeframeType => {timeframeType} ".format(timeframeType = timeframeType))
    result = None
    if(timeframeType=='MN1'): 
        result = month
    elif (timeframeType=='W1'): 
        result =  week
    elif (timeframeType=='D1'):
        result = day 
    elif(timeframeType[0]=='H'):
        result = hour * int(timeframeType[1])
    elif(timeframeType[0]=='M'):
        result = minute* int(timeframeType[1])
    logging.debug('result {result}'.format(result=result))
    logging.debug("========== END getDataRangeMT5() ==========\n")
    return result

def getDataRangeMT5(market, timeframe, from_datetime, to_datetime) :
    """ 
    @description:
    @param market: 
    @param timeframe: 
    @param from_datetime: 
    @param to_datetime: 
    """
    logging = Logging.getLogging()
    logging.debug("\n")
    logging.debug("========== START getDataRangeMT5() ==========")
    rates = mt5.copy_rates_range(market, switch_TIMEFRAME(timeframe), from_datetime, to_datetime)
    logging.info("result length for {market} with {timeframe} from {from_datetime} to {to_datetime} is {length} ".format(
        market=market, timeframe=timeframe, from_datetime=from_datetime, to_datetime= to_datetime, length=len(rates)))
    for rate in rates:
        logging.info(rate)
        logging.info(datetime.fromtimestamp(rate[0]))
    logging.debug("========== END getDataRangeMT5() ==========\n")
    