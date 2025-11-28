
import redis
r = redis.Redis('localhost',decode_responses=True)

token = '7997909143:AAHfZD84rN3LFmRwDbbSV8Ku55gpixno4Ps'
Dev_Zaid = token.split(':')[0]
sudo_id = 858985373
botUsername = 'Hdhdur7y3eybot'
from kvsqlite.sync import Client as DB
ytdb = DB('ytdb.sqlite')
sounddb = DB('sounddb.sqlite')
wsdb = DB('wsdb.sqlite')