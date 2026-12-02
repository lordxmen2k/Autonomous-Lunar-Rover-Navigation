import pathlib
import re

IDX = {
 'ch01': [('autonomy','autonomy'),('light-time delay','light-time delay'),
          ('regolith','regolith'),('slip','slip'),
          ('terrain-relative','terrain-relative navigation'),
          ('cost map','cost map'),('refus','refusal'),
          ('traversability','traversability')],
 'ch02': [('regolith','regolith'),('Bekker','Bekker parameters'),
          ('angle of internal friction','angle of internal friction'),
          ('drawbar pull','drawbar pull'),('crater','crater'),
          ('erosion','erosion'),('rubble','rubble'),
          ('regolith simulant','regolith simulant'),
          ('opposition effect','opposition effect'),
          ('fourteen-day night','lunar night'),
          ('diviner','Diviner')],
 'ch03': [('visual odometry','visual odometry'),('IMU','inertial measurement unit'),
          ('wheel odometry','wheel odometry'),('slip','slip'),
          ('pose estimate','pose estimation'),
          ('encoder','encoder'),('time synchronisation','time synchronisation'),
          ('terrain-relative','terrain-relative navigation'),
          ('drift','drift')],
 'ch04': [('cost of transport','cost of transport'),
          ('rocker-bogie','rocker-bogie'),('legged','legged locomotion'),
          ('SpaceBok','SpaceBok'),('flight heritage','flight heritage'),
          ('ExoMars','ExoMars'),('Yutu-2','Yutu-2'),
          ('Perseverance','Perseverance'),('Curiosity','Curiosity'),
          ('VIPER','VIPER'),('Apollo LRV','Apollo Lunar Roving Vehicle'),
          ('Pure-Pursuit','pure pursuit')],
 'ch05': [('stereo','stereo vision'),('disparity','disparity'),
          ('global shutter','global shutter'),('rolling shutter','rolling shutter'),
          ('scale ambiguity','scale ambiguity'),
          ('elevation map','elevation map'),
          ('bird\'s-eye','bird\'s-eye view'),('monocular','monocular vision'),
          ('baseline','baseline'),('focal length','focal length'),
          ('rectification','rectification')],
 'ch06': [('illumination','illumination'),('solar zenith','solar zenith angle'),
          ('opposition effect','opposition effect'),('shadow','shadow'),
          ('dust','dust'),('electrostatic','electrostatics'),
          ('thermal design','thermal design'),
          ('radioisotope','radioisotope heater'),('albedo','albedo'),
          ('airless','airless'),('contrast','illumination ratio')],
 'ch07': [('positive obstacle','positive obstacle'),
          ('negative obstacle','negative obstacle'),
          ('rock detection','rock detection'),('segmentation','segmentation'),
          ('crater detection','crater detection'),
          ('elevation map','elevation map'),
          ('traversability','traversability'),('shadow','shadow veto'),
          ('stereo matching','stereo matching'),
          ('consistency','left-right consistency')],
 'ch08': [('A*','A* search'),('D*','D* Lite'),('Field D*','Field D*'),
          ('GESTALT','GESTALT'),('cost map','cost map'),
          ('traversability','traversability'),('waypoint','waypoint'),
          ('stitch','incremental search'),('sampling-based','sampling-based planning'),
          ('state lattice','state lattice')],
 'ch09': [('CARLA','CARLA'),('Isaac Lab','Isaac Lab'),
          ('Gazebo','Gazebo'),('sim-to-real','sim-to-real'),
          ('domain randomisation','domain randomisation'),
          ('OmniLRS','OmniLRS'),('simulator','simulator'),
          ('headless','headless rendering'),('SceneRunner','ScenarioRunner'),
          ('Agentic CARLA','Agentic CARLA')],
 'ch10': [('cost map','cost map'),('traversability','traversability'),
          ('step height','step height'),('slope','slope limit'),
          ('occlusion','occlusion field'),('unknown terrain','unknown terrain'),
          ('roughness','roughness'),('elevation map','elevation map'),
          ('infinite cost','infinite cost')],
 'ch11': [('specific energy','specific energy'),
          ('rolling resistance','rolling resistance'),('slip','slip'),
          ('drawbar pull efficiency','drawbar pull efficiency'),
          ('Bekker','Bekker parameters'),('cost of transport','cost of transport'),
          ('illumination','illumination constraint'),
          ('traverse','traverse'),('grade term','grade term')],
 'ch12': [('local planner','local planner'),('arc','candidate arc'),
          ('candidate trajector','candidate trajectory'),('DWA','dynamic window approach'),
          ('refus','refusal'),('veto','veto'),('rove','rove'),
          ('behaviour','behaviour primitive'),('clearance','clearance')],
 'ch13': [('crater','crater'),('crater rim','crater rim'),
          ('crater detection','crater detection'),('Eagle Crater','Eagle Crater'),
          ('Spirit','Spirit'),('Opportunity','Opportunity'),
          ('negative obstacle','negative obstacle'),('ejecta','ejecta blanket'),
          ('Yutu','Yutu-2')],
 'ch14': [('rocker-bogie','rocker-bogie'),('differential','differential'),
          ('bogie','bogie'),('grouser','grouser'),('chassis','chassis'),
          ('wheel diameter','wheel diameter'),('clearance','ground clearance'),
          ('extrusion','aluminium extrusion'),('aluminium','aluminium'),
          ('suspension','suspension')],
 'ch15': [('motor','motor'),('torque','torque'),('drawbar pull','drawbar pull'),
          ('encoder','encoder'),('traction','traction'),('grouser','grouser'),
          ('differential steering','differential steering'),
          ('current sense','current sensing'),('slip','slip'),
          ('traction control','traction control')],
 'ch16': [('compute','compute'),('Jetson','Jetson'),('camera','camera'),
          ('global shutter','global shutter'),('IMU','inertial measurement unit'),
          ('battery','battery'),('solar','solar'),
          ('buck converter','buck converter'),('BMS','battery management system'),
          ('Orin Nano','Jetson Orin Nano'),('Raspberry Pi','Raspberry Pi'),
          ('OAK-D','Luxonis OAK-D'),('Pololu','Pololu'),('regulator','regulator')],
 'ch17': [('power budget','power budget'),('thermal','thermal design'),
          ('radiator','radiator'),('MMRTG','MMRTG'),('solar array','solar array'),
          ('dust','dust'),('eclipse','lunar night'),
          ('duty cycle','duty cycle'),('heater','heater'),
          ('radiation','radiation')],
 'ch18': [('bill of materials','bill of materials'),('Orin Nano','Jetson Orin Nano'),
          ('Raspberry Pi','Raspberry Pi'),('OAK-D','Luxonis OAK-D'),
          ('Pololu','Pololu'),('simulant','regolith simulant'),
          ('Jetson','Jetson'),('battery','battery')],
 'ch19': [('assembly','assembly'),('chassis pan','chassis pan'),
          ('calibration','calibration'),('emergency stop','emergency stop'),
          ('extrusion','aluminium extrusion'),('frame','frame'),
          ('simulant','regolith simulant'),('wiring','wiring')],
 'ch20': [('wiring','wiring'),('power rail','power rails'),
          ('star ground','star grounding'),('earth point','earth point'),
          ('shield','shielding'),('twist','twisted pair'),
          ('emergency stop','emergency stop'),('fuse','fuse'),
          ('connector','connector'),('bus','bus')],
 'ch21': [('software','software'),('ROS 2','ROS 2'),('Nav2','Nav2'),
          ('pipeline','pipeline'),('watchdog','watchdog'),('logging','logging'),
          ('timestamp','timestamping'),('node','node'),
          ('determin','determinism')],
 'ch22': [('bring-up','bring-up'),('calibration','calibration'),
          ('ground truth','ground truth'),('encoder','encoder'),
          ('gravity','gravity'),('simulant','regolith simulant'),
          ('emergency stop','emergency stop'),('odometer','odometer')],
 'ch23': [('testing','testing'),('drawbar pull','drawbar pull'),
          ('testbed','testbed'),('regression','regression test'),
          ('measurement','measurement'),('property','property test'),
          ('simulant','regolith simulant'),('uncertainty','uncertainty'),
          ('simulator','simulator')],
 'ch24': [('integration','integration'),('autonomy stack','autonomy stack'),
          ('verification','verification'),('failure','failure mode'),
          ('flight','flight readiness'),('watchdog','watchdog'),
          ('language model','language model'),('refus','refusal')],
}


def add_entries(path, terms):
    t = path.read_text(encoding='utf-8')
    lines = t.split('\n')
    placed = 0
    for needle, entry in terms:
        if ('idx{' + entry + '}') in t:
            continue
        for i, ln in enumerate(lines):
            s = ln.strip()
            if not s or s.startswith('\\') or s.startswith('%'):
                continue
            if '\\begin{table}' in s or s.endswith('\\\\'):
                continue
            if '$' in s and s.count('$') % 2 == 1:
                continue
            pos = ln.find(needle)
            if pos < 0:
                continue
            # do not insert inside a math run
            before = ln[:pos]
            if before.count('$') % 2 == 1:
                continue
            end = pos + len(needle)
            lines[i] = ln[:end] + '\\idx{' + entry + '}' + ln[end:]
            placed += 1
            break
    path.write_text('\n'.join(lines), encoding='utf-8')
    return placed


total = 0
for name, terms in IDX.items():
    p = pathlib.Path('source/chapters') / (name + '.tex')
    n = add_entries(p, terms)
    total += n
    print(f'{name}: {n} index entries placed')
print('total placed:', total)
