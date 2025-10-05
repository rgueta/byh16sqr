import serial # type: ignore
import json
import pathlib
import logging
import sys
import os


#----- logger section -----
logging.basicConfig(filename='history.log', level=logging.ERROR, 
                    format='%(asctime)s %(levelname)s %(name)s %(message)s')
logger=logging.getLogger(__name__)

conf = open(str(pathlib.Path().resolve()) + '/config.json')
config = json.loads(conf.read())
conf.close()

#region Sim800L declaration
gsm = serial.Serial(port=config['sim']['serial_port'], baudrate=config['sim']['serial_baud'])
#endregion

debugging = config['app']['debugging']

try:
    print('start gsm monitor')
    while True:
        response = gsm.readline() # type: ignore
        response = response.decode("utf-8")
        response = response[0:-2]
        if ',' in response:
            header = response.split(',')

        if debugging:
            print(response)

except KeyboardInterrupt:
    print('\nAdios.!')

except OSError:  # Open failed
    print('Error--> ', OSError)
    logger.error(OSError)
except SystemExit as e:
    logger.error(e)
    os._exit()
finally:
    # Liberar la cámara y cerrar todas las ventanas
    sys.exit()
