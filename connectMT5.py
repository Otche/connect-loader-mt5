#!/usr/bin/python3
import MetaTrader5._core as mt5
from log import Logging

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
