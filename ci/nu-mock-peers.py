import pathlib,os
p=pathlib.Path(os.environ['RUNNER_TEMP'])/'nu-peers';p.mkdir()
source=r'''#!/usr/bin/python3
import sys,json,time,os,pathlib
mode=pathlib.Path(sys.argv[0]).name
pathlib.Path(sys.argv[0]+'.pid').write_text(str(os.getpid()))
assert 'SMS_TEST_SECRET_SENTINEL' not in os.environ
assert os.environ['SOCIALMEDIASCRAPER_ENABLE_PAID_REQUESTS']=='false'
assert os.environ['SOCIALMEDIASCRAPER_PROCESS_BUDGET_USD']=='0'
initialized=False
for line in sys.stdin:
 m=json.loads(line)
 if m['method']=='initialize':
  if mode=='stall':time.sleep(60)
  if mode=='bad-json':print('not-json',flush=True);continue
  if mode=='oversized':print('x'*4194305,flush=True);continue
  if mode=='early-exit':sys.exit(3)
  print(json.dumps({'jsonrpc':'2.0','id':m['id'],'result':{'serverInfo':{'name':'wrong' if mode=='wrong-server' else 'socialmediascraper-mcp','version':'0.1.0'}}}),flush=True)
 elif m['method']=='notifications/initialized': initialized=True
 elif m['method']=='tools/call':
  assert initialized
  assert m['params']['name']=='search_operations'
  value={'ok':True,'request_sent':mode=='sent-true'}
  print(json.dumps({'jsonrpc':'2.0','id':m['id'],'result':{'content':[{'type':'text','text':json.dumps(value)}]}}),flush=True)
 else:sys.exit(4)
sys.exit(7 if mode=='nonzero-exit' else 0)
'''
for mode in ['success','wrong-server','bad-json','oversized','early-exit','stall','nonzero-exit','sent-true']:
 f=p/mode;f.write_text(source);f.chmod(0o755)
print(p)
