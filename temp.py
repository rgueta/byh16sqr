import json
import pathlib

conf = open(str(pathlib.Path().resolve()) + '/config.json')
config = json.loads(conf.read())
conf.close()


apn = config['sim']['apn']
apn_usr = config['sim']['APN_USER']
apn_pwd = config['sim']['APN_PWD']
cmd = 'AT+CSTT="%s","%s","%s"\r' % (apn,apn_usr,apn_pwd)


print(cmd)
