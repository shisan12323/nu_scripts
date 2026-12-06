"""Cloud-only synthetic Git revision fixture, no SDK/provider/model request."""
import pathlib,subprocess,os,json,sys
assert os.environ.get('GITHUB_ACTIONS')=='true','Public disposable CI only'
work=pathlib.Path(os.environ['RUNNER_TEMP'])/'sms-nupm-pin-fixture';assert not work.exists();work.mkdir()
repo=work/'source';repo.mkdir();pkg='sms_nupm_fixture'
def cmd(args,cwd=None):return subprocess.check_output(args,cwd=cwd,text=True).strip()
cmd(['git','init','-b','main'],repo)
cmd(['git','config','user.name','Synthetic local fixture'],repo)
cmd(['git','config','user.email','fixture@example.invalid'],repo)
url=repo.as_uri();cmd(['git','remote','add','origin',url],repo)
(repo/'nupm.nuon').write_text(json.dumps({'name':pkg,'type':'module','version':'0.0.1','description':'Synthetic local revision test only','license':'MIT'}))
(repo/pkg).mkdir();(repo/pkg/'mod.nu').write_text('export def marker [] { "A" }\n');(repo/pkg/'marker.txt').write_text('A')
cmd(['git','add','.'],repo);cmd(['git','commit','-m','Synthetic fixture A; never pushed'],repo);a=cmd(['git','rev-parse','HEAD'],repo)
(repo/pkg/'mod.nu').write_text('export def marker [] { "B" }\n');(repo/pkg/'marker.txt').write_text('B')
cmd(['git','add','.'],repo);cmd(['git','commit','-m','Synthetic fixture B; never pushed'],repo);b=cmd(['git','rev-parse','HEAD'],repo)
registry=work/'registry.nuon';registry.touch()
env=os.environ.copy()
for n,s in [('NUPM_HOME','home'),('NUPM_TEMP','temp'),('NUPM_CACHE','cache')]:env[n]=str(work/s)
env['NUPM_INDEX_PATH']=str(work/'registry-index.nuon');env['SMS_FIXTURE_REPO']=str(repo);env['SMS_FIXTURE_URL']=url;env['SMS_FIXTURE_A']=a;env['SMS_FIXTURE_B']=b;env['SMS_FIXTURE_REGISTRY']=str(registry)
base=pathlib.Path(__file__).resolve().parent
pub=base/'nupm-pin-publish.nu';install=base/'nupm-pin-install.nu'
pub.write_text("""use nupm-upstream/nupm
cd $env.SMS_FIXTURE_REPO
nupm publish $env.SMS_FIXTURE_REGISTRY --git --info {url: $env.SMS_FIXTURE_URL, revision: $env.SMS_FIXTURE_A} --path "." --save
""")
install.write_text("""use nupm-upstream/nupm
nupm install sms_nupm_fixture --registry $env.SMS_FIXTURE_REGISTRY --no-confirm
""")
results={}
for name,script in [('publish',pub),('install',install)]:
 r=subprocess.run(['nu','--no-config-file',str(script)],env=env,text=True,capture_output=True,timeout=60)
 print('NUPM_PROBE_STAGE '+name+' exit='+str(r.returncode),flush=True);print(r.stdout,flush=True);print(r.stderr,flush=True)
 results[name]={'exitCode':r.returncode,'stdout':r.stdout[-10000:],'stderr':r.stderr[-10000:]}
 if r.returncode and name=='publish':break
file=work/'home/modules'/pkg/'marker.txt';marker=file.read_text() if file.is_file() else None
heads=[]
for gitdir in (work/'cache').glob('git/*/.git'):
 heads.append(cmd(['git','rev-parse','HEAD'],gitdir.parent))
manager=cmd(['git','rev-parse','HEAD'],base/'nupm-upstream')
proof={'managerSource':manager,'nuVersion':cmd(['nu','--version']),'gitVersion':cmd(['git','--version']),'requestedRevisionA':a,'defaultRevisionB':b,'stages':results,'installedMarker':marker,'actualCacheHeads':heads,'pinHonored':results.get('install',{}).get('exitCode')==0 and marker=='A' and bool(heads) and all(h==a for h in heads),'syntheticLocalFixtureOnly':True,'fixtureCommitsPublished':False,'sdkInstalled':False,'registryPublished':False,'actualProviderModelPaidCalls':0,'browserCalls':0}
print('NUPM_REVISION_PROBE '+json.dumps(proof,sort_keys=True),flush=True)
# Clean only this job's own single fixture directory; no HOME/profile changes.
import shutil
shutil.rmtree(work)
print('NUPM_PRIVATE_FIXTURE_REMOVED',flush=True)
if not proof['pinHonored']:sys.exit(1)
