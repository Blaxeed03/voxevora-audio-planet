# per plugin: key,name,tagline,price_full,price_dec,shopify,youtube title,hashtags/tags, scenes[(heading,crop px|None,bullets,narration)]
P=[]
def add(**k): P.append(k)
add(key='analog-flux',name='BLAX Analog Flux',tag='Tube, tape and transformer saturation',full='14.99',dec='14.24',slug='blax-analog-flux',
title='Warm Up Any Mix: BLAX Analog Flux | Tube, Tape & Transformer Saturation VST3',
tags='analog saturation,tube saturation,tape saturation,transformer saturation,saturator plugin,harmonics,analog warmth,VST3 saturator,mixing plugin,BLAX Analog Flux,De Biasio Music Production',
scenes=[
('What it does',None,['Analog warmth and density','Voices, instruments, groups and mixes','VST3 · Windows 10/11, 64 bit'],"BLAX Analog Flux is an analog style saturator. It adds warmth, density and harmonics to vocals, instruments, groups and complete mixes."),
('Three circuits',(80,250,330,390),['TUBE','TAPE','TRANSFORMER'],"Choose one of three circuits. Tube, tape, or transformer. Each one gives a different colour to your source."),
('Harmonics',(800,250,1000,390),['ODD','EVEN','DUAL: both together'],"Then decide which harmonics you want. Odd, even, or dual, which combines both."),
('Drive and output',(210,60,830,280),['Drive: 0 to 36 dB','VU meter','Output gain: -24 to +12 dB'],"The big Drive knob pushes the circuit, up to thirty six decibels. The V U meter shows your level, and the Output control matches it again, from minus twenty four to plus twelve decibels."),
('Shape the colour',(260,270,800,400),['Bias · Tone (dark to bright)','Harmonics amount 0 to 100%','Mix for parallel saturation'],"Bias changes the behaviour of the valve. Tone goes from dark to bright. Harmonics sets how much is generated. And Mix blends the saturated signal with the dry one, for parallel processing."),
('Threshold and EQ',(30,510,480,640),['Threshold: soft compression, -36 to 0 dBFS','Three-band EQ, can be switched off','Low, mid and high: up to 15 dB'],"The Threshold control adds a soft compression to the saturation. There is also a switchable three band equalizer, with adjustable low, mid and high frequencies, and up to fifteen decibels of boost or cut."),
('Workflow',(30,400,1010,490),['Presets and A/B comparison','Save your settings','Resizable window, 4x oversampling'],"Presets, A B comparison and Save keep your workflow fast. The window is resizable, and processing runs with four times oversampling."),
('Tips',None,['Vocal: TUBE with EVEN harmonics','Bass bus: TAPE or TRANSFORMER','Compare at the same loudness'],"On vocals, try tube with even harmonics and moderate drive. On the bass bus, try tape or transformer. And always compare at the same loudness."),
])
add(key='digital-forge',name='BLAX Digital Forge',tag='Digital saturation and distortion',full='15',dec='14.25',slug='blax-digital-forge',
title='From Grit to Total Destruction: BLAX Digital Forge | Digital Distortion VST3',
tags='digital distortion,bitcrusher,wavefolder,soft clipper,hard clipper,saturation plugin,lo-fi effect,VST3 distortion,sound design,BLAX Digital Forge,De Biasio Music Production',
scenes=[
('What it does',None,['Controlled digital distortion','From gentle grit to extreme effects','VST3 · Windows 10/11, 64 bit'],"BLAX Digital Forge is a digital saturator and distortion. It goes from a gentle grit to extreme creative effects, always under control."),
('Four circuits',(265,190,795,300),['SOFT CLIP','HARD CLIP','WAVEFOLD','BITCRUSH'],"Four circuits. Soft Clip for smooth saturation. Hard Clip for a sharper edge. Wavefold for complex harmonics. And Bitcrush for digital degradation. Just tap one to activate it."),
('Drive and shape',(850,180,1100,450),['Drive: 0 to 36 dB','Dither and Safe Clip switches'],"The master encoder sets the Drive, up to thirty six decibels. Next to it you find the Dither switch, for the bitcrusher, and the Safe Clip protection."),
('Character controls',(75,475,640,570),['Character: shape depth','Asymmetry: -100 to +100%','Tone: dark to bright','Bit Depth: 4 to 16 bit'],"Character sets the depth of the shape. Asymmetry unbalances the curve. Tone moves the colour. And Bit Depth reduces the resolution, from sixteen down to four bits."),
('Crush and blend',(630,475,1110,570),['Sample Hold: 1x to 16x','Dry/Wet 0 to 100%','Output: -24 to +12 dB'],"Sample Hold lowers the effective sample rate, up to sixteen times. Dry Wet blends in parallel, and Output trims the final level."),
('Screens',(75,160,230,450),['Process · Waveform','EQ Touch · Meters','Presets'],"The buttons on the left open the Process page, the Waveform view, the touch equalizer, the Meters and the Presets."),
('Under the hood',None,['Stereo, Mono or Mid/Side','Oversampling up to 16x','Input, output and DC guards','Three-band EQ'],"You can process in stereo, mono, or mid side. Oversampling goes up to sixteen times to reduce aliasing. Input, output and D C guards keep the signal safe, and a three band equalizer is built in."),
('Workflow',(340,585,1160,630),['Presets · A/B · Copy and Paste','Save · Preferences','Resizable window'],"Presets, A B comparison, copy, paste and save are all on the bottom bar, and the window is fully resizable."),
])
add(key='better-juice',name='Juice Better Compressor',tag='Mix and mastering compressor',full='17',dec='16.15',slug='better-juice-compressor',
title='The Glue Your Mix Needs: Juice Better Compressor | Mix & Mastering VST3',
tags='compressor plugin,mastering compressor,mix bus compressor,glue compressor,punch compressor,parallel compression,VST3 compressor,mixing,Juice Better Compressor,De Biasio Music Production',
scenes=[
('What it does',None,['Dynamic control and cohesion','Mixes, groups and masters','Adjustable analog colour'],"Juice Better Compressor controls dynamics and brings cohesion to your mix, your groups and your master, with adjustable analog colour."),
('Threshold and makeup',(60,60,460,300),['Threshold: -40 to 0 dB','Makeup: -12 to +24 dB','VU meter'],"On the left, the large Threshold knob sets where compression starts, from minus forty to zero decibels. Makeup Gain restores the level, and the V U meter follows the signal."),
('Ratio and timing',(1025,140,1380,280),['Ratio: 1:1 to 10:1','Attack: 0.1 to 100 ms','Release: 20 to 2000 ms, or Auto','Warmth'],"On the right, Ratio goes from one to ten. Attack goes from zero point one to one hundred milliseconds. Release reaches two seconds, and can also work automatically. Warmth adds colour."),
('Dynamics page',(478,100,1005,310),['Input: ±24 dB','Soft Knee: 0 to 18 dB','Max gain reduction: 1 to 30 dB','Dry/Wet'],"In the centre display, set the input gain, the soft knee, the maximum gain reduction, and the Dry Wet balance for parallel compression. Gain reduction and loudness range are always visible."),
('Three characters',(478,95,1005,140),['CLEAN','GLUE','PUNCH','Analog Drive'],"Three characters change the personality. Clean, Glue and Punch. Analog Drive adds saturation on top."),
('Stereo and filters',None,['Sidechain high pass: 20 to 350 Hz','Stereo Link 0 to 100%','Output high-pass and low-pass filters'],"A sidechain high pass stops the bass from pumping the compressor. Stereo Link keeps the image stable, and high pass and low pass filters clean the output."),
('Workflow',(490,315,990,345),['A/B and Copy','Save and Load','Factory presets'],"Compare with A and B, copy settings, save, load, and start from the factory presets."),
('Tip',None,['Bus glue: ratio about 2:1','Medium attack, auto release','Character: GLUE'],"For bus glue, try a ratio of about two to one, medium attack, auto release and the Glue character."),
])
add(key='valvechild-670',name='ValveChild 670',tag='Tube-inspired stereo vari-mu compressor',full='21',dec='19.95',slug='valvechild-670-compressor-stereo',
title='Vintage-Style Glue: ValveChild 670 | Tube-Inspired Vari-Mu Stereo Compressor VST3',
tags='vari-mu compressor,tube compressor,vintage compressor,stereo compressor,bus compressor,mastering,VST3 compressor,vocal compressor,ValveChild 670,De Biasio Music Production',
scenes=[
('What it does',None,['Smooth, musical compression','Tube-inspired vari-mu design','Voices, instruments, groups, full mixes'],"ValveChild 670 is a tube inspired, vari mu style stereo compressor. It holds the sound together, softens the peaks and gives body to voices, instruments, groups and full mixes."),
('Two channels',(415,90,915,465),['Channel A and Channel B','Input gain: -20 to +20 dB','Threshold: independent per channel'],"Two independent channels, A and B. Each has its own Input Gain, from minus twenty to plus twenty decibels, and its own Threshold."),
('Time Constant',(780,90,960,465),['Six positions','Attack and release behaviour'],"The Time Constant switch offers six positions, which set how fast the compressor reacts and how it recovers."),
('AGC and metering',(965,120,1105,420),['AGC: Left, Right or Link','Meter: Input, GR or Output','Stereo Link'],"The A G C selector works on left, right, or linked. The metering switch shows input, gain reduction or output, and Stereo Link keeps a stable image."),
('Meters',(130,85,380,480),['One needle per channel','Power switch'],"Two large vintage style meters show each channel, and the power switch sits right below them."),
('Modern controls',(280,625,1100,700),['Dry/Wet 0 to 100%','Sidechain HPF 20 to 400 Hz','Output ±24 dB','Original mode · Oversampling up to 4x'],"Below you find the modern controls. Dry Wet for parallel compression. A sidechain high pass from twenty to four hundred hertz. Output gain. An Original Mode switch. And oversampling up to four times."),
('Tips',None,['Full mix: 1 to 3 dB of reduction','Slow time constant, linked','Vocals: push Input, trim Output'],"On a full mix, aim for one to three decibels of reduction with a slow time constant. On vocals, push the input and compensate with the output."),
])
add(key='aurel-m1',name='AUREL M1',tag='Studio preamp and eight-band Mid/Side EQ',full='30',dec='28.50',slug='aurel-m1',
title='Preamp + Mid/Side EQ in One: AUREL M1 | 4 Sound Characters, 8 Bands, VST3',
tags='preamp plugin,mid side EQ,analog EQ,channel colour,preamp saturation,mastering EQ,VST3 EQ,stereo width,AUREL M1,De Biasio Music Production',
scenes=[
('What it does',None,['Input stage with Drive and character','8-band EQ on Mid and Side','Double precision · mono and stereo'],"AUREL M1 colours and shapes your sound in a single plugin. A preamplifier input stage with drive and analog character, followed by an eight band equalizer that can work separately on the centre and on the sides."),
('Four characters',(20,135,370,175),['AUREL Reference','DBS SnowTec','DBS Solid Tech','DBS Apis Tech','Gain step: 20 to 60 dB'],"Four selectable sound characters. AUREL Reference, D B S SnowTec, D B S Solid Tech, and D B S Apis Tech. Next to the selector you choose the gain step, from twenty to sixty decibels."),
('Preamp controls',(20,165,650,275),['Input: -48 to +12 dB','Drive: 0 to 24 dB','Output: -36 to +18 dB','Pre high-pass · Noise level'],"Set the input trim, add up to twenty four decibels of Drive, and trim the output. There is also a pre high pass filter and an adjustable analog noise level."),
('Switches',(25,272,645,335),['PAD -20 · Pre HPF · Noise','Gain Match · Polarity · Mute','DC Guard · Ceiling · Circuit HQ','EQ Active · Delta · ADAA'],"A minus twenty decibel pad, polarity and mute, automatic gain matching, D C guard, ceiling, a high quality circuit mode and anti aliasing. Delta lets you hear only what the plugin is changing."),
('Virtual components',(665,140,1095,335),['Input, circuit and output meters','Input impedance: 600 ohm to 10 kOhm','Supply rail sag','Component tolerance'],"Three meters follow input, circuit and output. You can set the input impedance, from six hundred ohms to ten kilo ohms, and simulate power supply sag and component tolerance."),
('EQ display',(30,345,1095,465),['Mid curve and Side curve','Dashed preview of bypassed bands'],"The large display draws the Mid curve and the Side curve, and previews bypassed bands with a dashed line."),
('Filters and shelves',(20,470,290,665),['HPF 10 to 500 Hz, 12 or 24 dB/oct','LPF 2 to 22 kHz, 12 or 24 dB/oct','Low and high shelf: ±18 dB'],"Band one is a high pass filter and band eight a low pass, both at twelve or twenty four decibels per octave. Bands two and seven are low and high shelves."),
('Parametric bands',(290,470,825,665),['Low Mid · Mid 1 · Mid 2 · High Mid','Frequency, Q 0.35 to 8, gain ±18 dB','Route: Stereo, Mid or Side'],"Four parametric bands cover low mid to high mid, with frequency, Q and eighteen decibels of gain. Every band can be routed to stereo, mid or side. Oversampling is four or eight times."),
])
add(key='hyperion-9000',name='DBS Hyperion 9000',tag='Modular multi-effect rack',full='28.99',dec='27.54',slug='dbs-hyperion-9000',
title='A Whole FX Rack in One Plugin: DBS Hyperion 9000 | 16 Slots, 4 Chains, VST3',
tags='multi effects plugin,effects rack,modular effects,effect chain,sound design,parallel processing,VST3 effects,DBS Hyperion 9000,De Biasio Music Production',
scenes=[
('What it does',None,['A rack of effects in one plugin','4 chains, 16 slots','Serial or parallel'],"D B S Hyperion 9000 is a whole rack of effects in one plugin. Sixteen slots, organised in four chains, that can work in series or in parallel."),
('Chains',(225,65,710,235),['Each chain: on or off','Serial or parallel','Level 0 to 200%'],"Each chain can be switched on or off, set to serial or parallel, and given its own level, up to two hundred percent."),
('Slots',(230,230,850,335),['Load an algorithm in each slot','Three parameters per slot','Wet/Dry per slot'],"In every slot you load an algorithm from the list, up to modulated hall reverb. Each slot gives you three parameters and its own wet dry mix."),
('Four pages',(235,338,835,368),['CHAINS','ALGORITHM','MODS','MATRIX'],"Four pages organise your work. Chains, Algorithm, Mods for modulation, and Matrix for routing."),
('Front panel',(60,90,215,415),['Power','Session · Routing','Algorithms · System'],"On the left, power, and the Session, Routing, Algorithms and System buttons."),
('Encoder',(855,30,1095,330),['Function keys F1 to F4','Large encoder','Master bypass'],"On the right, four function keys, a large encoder and the master bypass."),
('Levels',(430,240,1095,445),['Input and Output: -24 to +12 dB','Master wet','Peak meters and Loudness Range'],"Large Input and Output knobs range from minus twenty four to plus twelve decibels. A master wet control blends everything, with peak meters and loudness range."),
('Sessions',None,['Ready sessions: Clean rack, Vocal space','Snapshot A','Save inside your DAW project'],"Start from a ready made session, such as Clean rack or Vocal space, use the snapshot to compare, and your settings are saved with your project."),
])
add(key='grand-tube-channel',name='DBS Grand Tube Channel',tag='Tube-style channel strip: EQ + compressor',full='22',dec='20.90',slug='dbs-grand-tube-channel',
title='The Complete Tube-Style Channel: DBS Grand Tube Channel | EQ + Leveling Compressor VST3',
tags='channel strip,tube channel strip,tube EQ,leveling amplifier,vocal chain,vocal compressor,VST3 channel strip,DBS Grand Tube Channel,De Biasio Music Production',
scenes=[
('What it does',None,['Four-band equalizer','Leveling compressor','Voices, instruments and groups'],"D B S Grand Tube Channel is a complete tube inspired channel strip. A four band equalizer and a leveling compressor, to give body and control to voices, instruments and groups."),
('Low and low mid',(45,138,485,305),['Low: 33 to 390 Hz, shelf or bell','Low Mid: 250 to 1200 Hz','Bandwidth and gain 0 to 18 dB','Mode: Cut or Boost'],"The low band works from thirty three to three hundred ninety hertz, as shelf or bell. The low mid covers two hundred fifty to twelve hundred hertz. Choose cut or boost, set the bandwidth, and dial up to eighteen decibels."),
('High mid and high',(490,138,930,305),['High Mid: 1 to 5.6 kHz','High: 3.3 to 15 kHz, shelf or bell','Cut or Boost, up to 18 dB'],"The high mid covers one to five point six kilohertz, and the high band reaches fifteen kilohertz, again with shelf or bell."),
('Filters and output',(465,30,940,125),['Low Cut up to 82 Hz','High Cut up to 18 kHz','EQ output -30 to +10 dB','EQ on/off'],"Low cut and high cut filters, an E Q output control, and a switch to bypass the equalizer. Input and output V U meters keep your gain staging honest."),
('Compressor',(45,325,460,455),['Attack and Release: fast to slow','Reduction 0 to 100%','Makeup -12 to +24 dB'],"The tube leveling amplifier has attack and release selectors, a Reduction control, and Makeup gain."),
('Meter and switches',(480,345,930,450),['Gain reduction meter','Compressor on/off','Stereo Link'],"A large gain reduction meter shows the work being done, with switches for the compressor, stereo link and the meter."),
('Signal conditioning',(45,460,645,575),['Detector low cut 0 to 600 Hz','External sidechain','Saturation 0 to 100%','Wet for parallel compression'],"Signal conditioning adds a detector low cut, an external sidechain input, saturation up to one hundred percent, and a Wet control for parallel compression."),
('Signal order',(690,465,900,545),['EQ then compressor','or compressor then EQ'],"Finally, choose the order. Equalizer into compressor, to control the tone you built, or compressor into equalizer, to refine it afterwards."),
])
add(key='aegis-tp',name='BLAX Aegis TP',tag='Mix and mastering limiter',full='18.76',dec='17.82',slug='blax-aegis-tp-limiter',
title='Loud and Controlled: BLAX Aegis TP | Mastering Limiter VST3 with 5 Modes',
tags='limiter plugin,mastering limiter,loudness,maximizer,brickwall limiter,streaming master,VST3 limiter,mastering,BLAX Aegis TP,De Biasio Music Production',
scenes=[
('What it does',None,['More perceived loudness','Peaks held at your ceiling','Level, dynamics and stereo analysis'],"BLAX Aegis TP is a limiter for mix and mastering. It raises the perceived loudness and keeps your peaks within the ceiling you choose, with analysis of levels, dynamics and stereo image."),
('Input and threshold',(30,130,200,535),['Input Drive: -12 to +24 dB','Threshold: -24 to 0 dBFS'],"On the left, Input drives the signal, and Threshold sets where limiting begins."),
('Five modes',(30,575,190,755),['MASTERING','AGGRESSIVE','CLEAN','PUNCH','VINTAGE'],"Five limiter modes. Mastering, Aggressive, Clean, Punch and Vintage."),
('Main controls',(215,590,975,785),['Ceiling: -6 to 0 dB','Release: 10 to 600 ms, or Auto','Stereo Link 0 to 100%','Transient -100 to +100%'],"Ceiling sets the maximum output. Release goes from ten to six hundred milliseconds, with an adaptive automatic mode. Stereo Link controls how the channels work together, and Transient shapes the attack of your material."),
('Processing',(1000,580,1160,750),['Interpolated peak detector','5 ms look-ahead','ISP headroom guard','24-bit TPDF dither'],"The processing section holds the interpolated peak detector, five milliseconds of look ahead, the inter sample peak guard and twenty four bit dither. Please note: the peak meter is not a certified true peak meter, so check streaming deliveries with an external one."),
('Display and pages',(205,125,990,535),['Limiter · EQ · Metering','Analysis · Presets · Prefs','Real-time level history'],"The central display shows the level history in real time. The tabs open the equalizer, metering, spectrum analysis, presets and preferences. Analog warmth is also available."),
('Workflow',(25,800,1170,875),['A/B, Copy, Paste','Undo and Redo','Presets and Save'],"A B comparison, copy and paste, undo and redo, factory and user presets are all on the bottom bar."),
('Tip',None,['Ceiling at -1 dB','Lower Threshold to taste','Compare at equal loudness'],"Start with the ceiling at minus one decibel, then lower the threshold until you reach the loudness you want."),
])
add(key='prism-eq',name='DBS Prism EQ',tag='Eight-band parametric equalizer',full='15.99',dec='15.19',slug='dbs-prism-eq',
title='Surgical and Musical: DBS Prism EQ | 8 Bands, Live Spectrum, 155 Programs VST3',
tags='parametric EQ,equalizer plugin,8 band EQ,spectrum analyzer,mixing EQ,mastering EQ,VST3 EQ,EQ presets,DBS Prism EQ,De Biasio Music Production',
scenes=[
('What it does',None,['Eight parametric bands','Real-time spectrum analyzer','155 programs'],"D B S Prism E Q is an eight band parametric equalizer for mixing and mastering, with a real time spectrum analyzer."),
('Spectrum display',(20,140,1135,380),['Response curve and live spectrum','Coloured band nodes','Stereo output meters'],"The display shows your response curve over the live spectrum, with a coloured node for every band and stereo meters on the right."),
('Selected band',(20,400,1135,500),['Pick a band 1 to 8','Frequency, Gain, Q / Width','Band type shown'],"Select any band from one to eight and control frequency, gain and Q from the large knobs, with the filter type written next to them."),
('All bands at once',(20,510,1135,835),['Gain ±18 dB per band','Q up to 12','Every band always visible'],"All eight bands are also visible together, each with frequency, gain and Q. Gain is plus or minus eighteen decibels, and Q goes up to twelve for surgical work."),
('Low and High Cut',(20,680,235,835),['Low Cut: 20 to 1000 Hz','High Cut: 1 to 20 kHz','12 dB per octave'],"The Low Cut goes from twenty to one thousand hertz, and the High Cut from one to twenty kilohertz, both at twelve decibels per octave."),
('155 programs',(320,75,710,125),['150 curves in 10 categories','4 original presets','INIT'],"One hundred fifty five programs are included. One hundred fifty curves in ten categories, four original presets and an init setting."),
('Analyzer and workflow',(20,845,1135,930),['Spectrum and Hold','Output ±18 dB','A/B, Copy, Save, Load, Init'],"Turn the analyzer on, freeze it with Hold, trim the output, compare with A and B, and save or load your own settings."),
('Tip',None,['Cut before you boost','Compare at equal loudness'],"A good rule: cut before you boost, and always compare at the same loudness."),
])
INTRO="Welcome to Voxevora Audio Planet, the home of De Biasio Music Production software: the DBS Universal DAW Converter and a collection of V S T 3 plugins. Today we explore "
OUTRO="Thank you for watching. On our website you can try the software free for fourteen days, buy it from our Gumroad or Shopify store, and write to us. You will find every contact on screen and in the description."
SITE='https://voxevora-audio-planet.onrender.com';MAIL='debiasiomusicproduction@gmail.com';GUM='https://debiasioproduction.gumroad.com/';SHOP='https://8fb5gd-hp.myshopify.com'
