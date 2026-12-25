import base64, html, json, sys
S = sys.argv[1]

S_, L_, U_ = "sure", "likely", "unsure"

import importlib.util
spec=importlib.util.spec_from_file_location("pd", S+"/pages_data.py"); pd=importlib.util.module_from_spec(spec); spec.loader.exec_module(pd); PAGES=pd.PAGES
spec2=importlib.util.spec_from_file_location("pd2", S+"/pages_data_1_26.py"); pd2=importlib.util.module_from_spec(spec2); spec2.loader.exec_module(pd2); PAGES=pd2.PAGES_1_26+PAGES
spec3=importlib.util.spec_from_file_location("pd3", S+"/pages_data_37_56.py"); pd3=importlib.util.module_from_spec(spec3); spec3.loader.exec_module(pd3); PAGES=PAGES+pd3.PAGES_37_56
spec4=importlib.util.spec_from_file_location("pd4", S+"/pages_data_57_76.py"); pd4=importlib.util.module_from_spec(spec4); spec4.loader.exec_module(pd4); PAGES=PAGES+pd4.PAGES_57_76
spec5=importlib.util.spec_from_file_location("pd5", S+"/pages_data_77_96.py"); pd5=importlib.util.module_from_spec(spec5); spec5.loader.exec_module(pd5); PAGES=PAGES+pd5.PAGES_77_96
spec6=importlib.util.spec_from_file_location("pd6", S+"/pages_data_97_106.py"); pd6=importlib.util.module_from_spec(spec6); spec6.loader.exec_module(pd6); PAGES=PAGES+pd6.PAGES_97_106
spec7=importlib.util.spec_from_file_location("pd7", S+"/pages_data_107_116.py"); pd7=importlib.util.module_from_spec(spec7); spec7.loader.exec_module(pd7); PAGES=PAGES+pd7.PAGES_107_116
spec8=importlib.util.spec_from_file_location("pd8", S+"/pages_data_117_121.py"); pd8=importlib.util.module_from_spec(spec8); spec8.loader.exec_module(pd8); PAGES=PAGES+pd8.PAGES_117_121
spec9=importlib.util.spec_from_file_location("pd9", S+"/pages_data_122_126.py"); pd9=importlib.util.module_from_spec(spec9); spec9.loader.exec_module(pd9); PAGES=PAGES+pd9.PAGES_122_126
spec10=importlib.util.spec_from_file_location("pd10", S+"/pages_data_127_131.py"); pd10=importlib.util.module_from_spec(spec10); spec10.loader.exec_module(pd10); PAGES=PAGES+pd10.PAGES_127_131
spec11=importlib.util.spec_from_file_location("pd11", S+"/pages_data_132_136.py"); pd11=importlib.util.module_from_spec(spec11); spec11.loader.exec_module(pd11); PAGES=PAGES+pd11.PAGES_132_136
spec12=importlib.util.spec_from_file_location("pd12", S+"/pages_data_137_141.py"); pd12=importlib.util.module_from_spec(spec12); spec12.loader.exec_module(pd12); PAGES=PAGES+pd12.PAGES_137_141
spec13=importlib.util.spec_from_file_location("pd13", S+"/pages_data_142_146.py"); pd13=importlib.util.module_from_spec(spec13); spec13.loader.exec_module(pd13); PAGES=PAGES+pd13.PAGES_142_146
spec14=importlib.util.spec_from_file_location("pd14", S+"/pages_data_147_151.py"); pd14=importlib.util.module_from_spec(spec14); spec14.loader.exec_module(pd14); PAGES=PAGES+pd14.PAGES_147_151
spec15=importlib.util.spec_from_file_location("pd15", S+"/pages_data_152_156.py"); pd15=importlib.util.module_from_spec(spec15); spec15.loader.exec_module(pd15); PAGES=PAGES+pd15.PAGES_152_156
spec16=importlib.util.spec_from_file_location("pd16", S+"/pages_data_157_161.py"); pd16=importlib.util.module_from_spec(spec16); spec16.loader.exec_module(pd16); PAGES=PAGES+pd16.PAGES_157_161
spec17=importlib.util.spec_from_file_location("pd17", S+"/pages_data_162_166.py"); pd17=importlib.util.module_from_spec(spec17); spec17.loader.exec_module(pd17); PAGES=PAGES+pd17.PAGES_162_166
for _nm,_var in (("pages_data_167_171.py","PAGES_167_171"),("pages_data_172_176.py","PAGES_172_176"),("pages_data_177_181.py","PAGES_177_181"),("pages_data_182_186.py","PAGES_182_186"),("pages_data_187_191.py","PAGES_187_191"),("pages_data_192_196.py","PAGES_192_196"),("pages_data_197_201.py","PAGES_197_201"),("pages_data_202_206.py","PAGES_202_206"),("pages_data_207_211.py","PAGES_207_211"),("pages_data_212_216.py","PAGES_212_216"),("pages_data_217_221.py","PAGES_217_221"),("pages_data_222_226.py","PAGES_222_226"),("pages_data_227_231.py","PAGES_227_231"),("pages_data_232_236.py","PAGES_232_236"),("pages_data_237_241.py","PAGES_237_241"),("pages_data_242_246.py","PAGES_242_246"),("pages_data_247_251.py","PAGES_247_251"),("pages_data_252_256.py","PAGES_252_256"),("pages_data_257_261.py","PAGES_257_261"),("pages_data_262_262.py","PAGES_262_262"),("pages_data_263_263.py","PAGES_263_263"),("pages_data_264_264.py","PAGES_264_264"),("pages_data_265_265.py","PAGES_265_265"),("pages_data_266_266.py","PAGES_266_266"),("pages_data_267_267.py","PAGES_267_267"),("pages_data_268_268.py","PAGES_268_268"),("pages_data_269_269.py","PAGES_269_269"),("pages_data_270_270.py","PAGES_270_270"),("pages_data_271_271.py","PAGES_271_271"),("pages_data_272_272.py","PAGES_272_272"),("pages_data_273_273.py","PAGES_273_273"),("pages_data_274_274.py","PAGES_274_274"),("pages_data_275_275.py","PAGES_275_275"),("pages_data_276_276.py","PAGES_276_276"),("pages_data_277_277.py","PAGES_277_277"),("pages_data_278_278.py","PAGES_278_278"),("pages_data_279_279.py","PAGES_279_279"),("pages_data_280_280.py","PAGES_280_280"),("pages_data_281_281.py","PAGES_281_281"),("pages_data_282_282.py","PAGES_282_282"),("pages_data_283_283.py","PAGES_283_283"),("pages_data_284_284.py","PAGES_284_284"),("pages_data_285_285.py","PAGES_285_285"),("pages_data_286_286.py","PAGES_286_286"),("pages_data_287_287.py","PAGES_287_287"),("pages_data_288_288.py","PAGES_288_288"),("pages_data_289_289.py","PAGES_289_289"),("pages_data_290_290.py","PAGES_290_290"),("pages_data_291_291.py","PAGES_291_291"),("pages_data_292_292.py","PAGES_292_292"),("pages_data_293_293.py","PAGES_293_293"),("pages_data_294_294.py","PAGES_294_294"),("pages_data_295_295.py","PAGES_295_295"),("pages_data_296_296.py","PAGES_296_296"),("pages_data_297_297.py","PAGES_297_297"),("pages_data_298_298.py","PAGES_298_298"),("pages_data_299_299.py","PAGES_299_299"),("pages_data_300_300.py","PAGES_300_300"),("pages_data_301_301.py","PAGES_301_301"),("pages_data_302_302.py","PAGES_302_302"),("pages_data_303_303.py","PAGES_303_303"),("pages_data_304_304.py","PAGES_304_304"),("pages_data_305_305.py","PAGES_305_305"),("pages_data_306_306.py","PAGES_306_306"),("pages_data_307_307.py","PAGES_307_307"),("pages_data_308_308.py","PAGES_308_308"),("pages_data_309_309.py","PAGES_309_309"),("pages_data_310_310.py","PAGES_310_310"),("pages_data_311_311.py","PAGES_311_311"),("pages_data_312_312.py","PAGES_312_312"),("pages_data_313_313.py","PAGES_313_313"),("pages_data_314_314.py","PAGES_314_314"),("pages_data_315_315.py","PAGES_315_315"),("pages_data_316_316.py","PAGES_316_316"),("pages_data_317_317.py","PAGES_317_317"),("pages_data_318_318.py","PAGES_318_318"),("pages_data_319_319.py","PAGES_319_319"),("pages_data_320_320.py","PAGES_320_320"),("pages_data_321_321.py","PAGES_321_321"),("pages_data_322_322.py","PAGES_322_322"),("pages_data_323_323.py","PAGES_323_323"),("pages_data_324_324.py","PAGES_324_324"),("pages_data_325_325.py","PAGES_325_325"),("pages_data_326_326.py","PAGES_326_326"),("pages_data_327_327.py","PAGES_327_327"),("pages_data_328_328.py","PAGES_328_328"),("pages_data_329_329.py","PAGES_329_329"),("pages_data_330_330.py","PAGES_330_330"),("pages_data_331_331.py","PAGES_331_331"),("pages_data_332_332.py","PAGES_332_332"),("pages_data_333_333.py","PAGES_333_333"),("pages_data_334_334.py","PAGES_334_334"),("pages_data_335_335.py","PAGES_335_335"),("pages_data_336_336.py","PAGES_336_336"),("pages_data_337_337.py","PAGES_337_337"),("pages_data_338_338.py","PAGES_338_338"),("pages_data_339_339.py","PAGES_339_339"),("pages_data_340_340.py","PAGES_340_340"),("pages_data_341_341.py","PAGES_341_341"),("pages_data_342_342.py","PAGES_342_342"),("pages_data_343_343.py","PAGES_343_343"),("pages_data_344_344.py","PAGES_344_344"),("pages_data_345_345.py","PAGES_345_345"),("pages_data_346_346.py","PAGES_346_346"),("pages_data_347_347.py","PAGES_347_347"),("pages_data_348_348.py","PAGES_348_348"),("pages_data_349_349.py","PAGES_349_349"),("pages_data_350_350.py","PAGES_350_350"),("pages_data_351_351.py","PAGES_351_351"),("pages_data_352_352.py","PAGES_352_352"),("pages_data_353_353.py","PAGES_353_353"),("pages_data_354_354.py","PAGES_354_354"),("pages_data_355_355.py","PAGES_355_355"),("pages_data_356_356.py","PAGES_356_356"),("pages_data_357_357.py","PAGES_357_357"),("pages_data_358_358.py","PAGES_358_358"),("pages_data_359_359.py","PAGES_359_359"),("pages_data_360_360.py","PAGES_360_360"),("pages_data_361_361.py","PAGES_361_361"),("pages_data_362_362.py","PAGES_362_362"),("pages_data_363_363.py","PAGES_363_363"),("pages_data_364_364.py","PAGES_364_364"),("pages_data_365_365.py","PAGES_365_365"),("pages_data_366_366.py","PAGES_366_366"),("pages_data_367_367.py","PAGES_367_367"),("pages_data_368_368.py","PAGES_368_368"),("pages_data_369_369.py","PAGES_369_369"),("pages_data_370_370.py","PAGES_370_370"),("pages_data_371_371.py","PAGES_371_371"),("pages_data_372_372.py","PAGES_372_372"),("pages_data_373_373.py","PAGES_373_373"),("pages_data_374_374.py","PAGES_374_374"),("pages_data_375_375.py","PAGES_375_375"),("pages_data_376_376.py","PAGES_376_376"),("pages_data_377_377.py","PAGES_377_377"),("pages_data_378_378.py","PAGES_378_378"),("pages_data_379_379.py","PAGES_379_379"),("pages_data_380_380.py","PAGES_380_380"),("pages_data_381_381.py","PAGES_381_381"),("pages_data_382_382.py","PAGES_382_382"),("pages_data_383_383.py","PAGES_383_383"),("pages_data_384_384.py","PAGES_384_384"),("pages_data_385_385.py","PAGES_385_385"),("pages_data_386_386.py","PAGES_386_386"),("pages_data_387_387.py","PAGES_387_387"),("pages_data_388_388.py","PAGES_388_388"),("pages_data_389_389.py","PAGES_389_389"),("pages_data_390_390.py","PAGES_390_390"),("pages_data_391_391.py","PAGES_391_391"),("pages_data_392_392.py","PAGES_392_392"),("pages_data_393_393.py","PAGES_393_393"),("pages_data_394_394.py","PAGES_394_394"),("pages_data_395_395.py","PAGES_395_395"),("pages_data_396_396.py","PAGES_396_396"),("pages_data_397_397.py","PAGES_397_397"),("pages_data_398_398.py","PAGES_398_398"),("pages_data_399_399.py","PAGES_399_399"),("pages_data_400_400.py","PAGES_400_400"),("pages_data_401_401.py","PAGES_401_401"),("pages_data_402_402.py","PAGES_402_402"),("pages_data_403_403.py","PAGES_403_403"),("pages_data_404_404.py","PAGES_404_404"),("pages_data_405_405.py","PAGES_405_405"),("pages_data_406_406.py","PAGES_406_406"),("pages_data_407_407.py","PAGES_407_407"),("pages_data_408_408.py","PAGES_408_408"),("pages_data_409_409.py","PAGES_409_409"),("pages_data_410_410.py","PAGES_410_410"),("pages_data_411_411.py","PAGES_411_411"),("pages_data_412_412.py","PAGES_412_412"),("pages_data_413_413.py","PAGES_413_413"),("pages_data_414_414.py","PAGES_414_414"),("pages_data_415_415.py","PAGES_415_415"),("pages_data_416_416.py","PAGES_416_416"),("pages_data_417_417.py","PAGES_417_417"),("pages_data_418_418.py","PAGES_418_418"),("pages_data_419_419.py","PAGES_419_419"),("pages_data_420_420.py","PAGES_420_420"),("pages_data_421_421.py","PAGES_421_421"),("pages_data_422_422.py","PAGES_422_422"),("pages_data_423_423.py","PAGES_423_423"),("pages_data_424_424.py","PAGES_424_424"),("pages_data_425_425.py","PAGES_425_425"),("pages_data_426_426.py","PAGES_426_426"),("pages_data_427_427.py","PAGES_427_427"),("pages_data_428_428.py","PAGES_428_428"),("pages_data_429_429.py","PAGES_429_429"),("pages_data_430_430.py","PAGES_430_430"),("pages_data_431_431.py","PAGES_431_431"),("pages_data_432_432.py","PAGES_432_432"),("pages_data_433_433.py","PAGES_433_433"),("pages_data_434_434.py","PAGES_434_434"),("pages_data_435_435.py","PAGES_435_435"),("pages_data_436_436.py","PAGES_436_436"),("pages_data_437_437.py","PAGES_437_437"),("pages_data_438_438.py","PAGES_438_438"),("pages_data_439_439.py","PAGES_439_439"),("pages_data_440_440.py","PAGES_440_440"),("pages_data_441_441.py","PAGES_441_441"),("pages_data_442_442.py","PAGES_442_442"),("pages_data_443_443.py","PAGES_443_443"),("pages_data_444_444.py","PAGES_444_444"),("pages_data_445_445.py","PAGES_445_445"),("pages_data_446_446.py","PAGES_446_446"),("pages_data_447_447.py","PAGES_447_447"),("pages_data_448_448.py","PAGES_448_448"),("pages_data_449_449.py","PAGES_449_449"),("pages_data_450_450.py","PAGES_450_450"),("pages_data_451_451.py","PAGES_451_451"),("pages_data_452_452.py","PAGES_452_452"),("pages_data_453_453.py","PAGES_453_453"),("pages_data_454_454.py","PAGES_454_454"),("pages_data_455_455.py","PAGES_455_455"),("pages_data_456_456.py","PAGES_456_456"),("pages_data_457_457.py","PAGES_457_457"),("pages_data_458_458.py","PAGES_458_458"),("pages_data_459_459.py","PAGES_459_459"),("pages_data_460_460.py","PAGES_460_460"),("pages_data_461_461.py","PAGES_461_461"),("pages_data_462_462.py","PAGES_462_462"),("pages_data_463_463.py","PAGES_463_463"),("pages_data_464_464.py","PAGES_464_464"),("pages_data_465_465.py","PAGES_465_465"),("pages_data_466_466.py","PAGES_466_466"),("pages_data_467_467.py","PAGES_467_467"),("pages_data_468_468.py","PAGES_468_468"),("pages_data_469_469.py","PAGES_469_469"),("pages_data_470_470.py","PAGES_470_470"),("pages_data_471_471.py","PAGES_471_471"),("pages_data_472_472.py","PAGES_472_472"),("pages_data_473_473.py","PAGES_473_473"),("pages_data_474_474.py","PAGES_474_474"),("pages_data_475_475.py","PAGES_475_475"),("pages_data_476_476.py","PAGES_476_476"),("pages_data_477_477.py","PAGES_477_477"),("pages_data_478_478.py","PAGES_478_478"),("pages_data_479_479.py","PAGES_479_479"),("pages_data_480_480.py","PAGES_480_480"),("pages_data_481_481.py","PAGES_481_481"),("pages_data_482_482.py","PAGES_482_482"),("pages_data_483_483.py","PAGES_483_483"),("pages_data_484_484.py","PAGES_484_484"),("pages_data_485_485.py","PAGES_485_485"),("pages_data_486_486.py","PAGES_486_486"),("pages_data_487_487.py","PAGES_487_487"),("pages_data_488_488.py","PAGES_488_488"),("pages_data_489_489.py","PAGES_489_489"),("pages_data_490_490.py","PAGES_490_490"),("pages_data_491_491.py","PAGES_491_491"),("pages_data_492_492.py","PAGES_492_492")):
    _s=importlib.util.spec_from_file_location(_var, S+"/"+_nm); _m=importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); PAGES=PAGES+getattr(_m,_var)
PAGES=[p for p in PAGES if p['n']>=27]  # л. 1–26 (встъпителни листове) не са по темата и не се листват

import os
VER=set(int(x) for x in open(S+'/verified.txt').read().split()) if os.path.exists(S+'/verified.txt') else set()
UNVERIFIED=lambda n: 37<=n<=96 and n not in VER
WARN='Внимание: тази страница още не е проверена повторно по външните ресурси. Първият ѝ прочит може да съдържа съществени грешки, включително погрешно предадено съдържание. '
import glob
for _f in sorted(glob.glob(S+'/pages_rev_*.py')):
    _sp=importlib.util.spec_from_file_location('rv',_f); _m=importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
    _d={p['n']:p for p in _m.PAGES_REV}
    PAGES=[_d.get(p['n'],p) for p in PAGES]
LBL = {S_: "сигурно", L_: "вероятно", U_: "несигурно"}
e = html.escape

def img_b64(n):
    return f"img/p{n:03d}.jpg"

import re as _re0
FLOWNS=set()
for _f in glob.glob(S+'/flow_[0-9]*.json'):
    for _p in json.load(open(_f,encoding='utf-8'))['paragraphs']:
        FLOWNS|={int(x) for x in _re0.findall(r'@@(\d+)@@',_p)}

def ebg(s):
    # Българският превод по страници: <l>…</l> = вероятно четене, <u>…</u> = несигурно четене.
    t = e(s)
    t = _re0.sub(r'&lt;l&gt;(.*?)&lt;/l&gt;', r'<span class="lk">\1</span>', t, flags=_re0.S)
    t = _re0.sub(r'&lt;u&gt;(.*?)&lt;/u&gt;', r'<span class="un">\1</span>', t, flags=_re0.S)
    return t

def render_page(p):
    n = p["n"]
    pid = f"p{n:03d}"
    if p.get("empty"):
        return f'''
<article class="page empty" id="{pid}">
  <header class="ph"><div class="num">{n:03d}</div><div class="phm"><h2>Празна страница</h2><p class="meta">Условен номер {n} на сайта на BNE · {e(p["folio"])}</p></div></header>
  <div class="panel emptyp"><figure class="scan small"><img loading="lazy" alt="Снимка на страница {n}" src="{img_b64(n)}"></figure><p class="cover">{e(p["cover"])}</p></div>
</article>'''

    frag_orig = []
    frag_tr = []
    for i, (c, gr, bg, note) in enumerate(p["frags"], 1):
        frag_orig.append(
            f'<li class="frag"><span class="badge {c}">{LBL[c]}</span>'
            f'<p class="gr" lang="grc">{e(gr)}</p>'
            + (f'<p class="fn">{e(note)}</p>' if note else "") + "</li>")
        frag_tr.append(
            f'<li class="frag"><span class="badge {c}">{LBL[c]}</span>'
            f'<p class="bg">{ebg(bg)}</p><p class="grmini" lang="grc">{e(gr)}</p></li>')
    notes = "".join(f"<h4>{e(t)}</h4><p>{e(b)}</p>" for t, b in p["notes"])
    return f'''
<article class="page" id="{pid}" data-page="{pid}">
  <header class="ph">
    <div class="num" aria-label="Страница {n}">{n:03d}</div>
    <div class="phm">
      <h2>{e(p["title"])}</h2>
      <p class="meta">Условен номер {n} на сайта на BNE · {e(p["folio"])}{(' · <a class="tolf" href="#flow" data-n="'+f"{n:03d}"+'">Свързан текст ↗</a>') if n in FLOWNS else ""}</p>
    </div>
  </header>
  <div class="tabs" role="tablist" aria-label="Раздели за страница {n}">
    <button role="tab" id="{pid}-t1" aria-selected="true" aria-controls="{pid}-o" data-tab="o">Оригинал</button>
    <button role="tab" id="{pid}-t2" aria-selected="false" aria-controls="{pid}-t" data-tab="t" tabindex="-1">Превод</button>
    <button role="tab" id="{pid}-t3" aria-selected="false" aria-controls="{pid}-n" data-tab="n" tabindex="-1">Бележки</button>
  </div>
  <section class="panel" id="{pid}-o" role="tabpanel" aria-labelledby="{pid}-t1">
    <div class="orig">
      <figure class="scan"><img loading="lazy" alt="Снимка на страница {n} от ръкописа" src="{img_b64(n)}"></figure>
      <div class="read">
        <p class="cover">{("<strong class=\"warn\">"+WARN+"</strong>") if UNVERIFIED(n) else ""}{e(p["cover"])}</p>
        <h3>Мой препис (частичен)</h3>
        <ul class="frags">{"".join(frag_orig)}</ul>
      </div>
    </div>
  </section>
  <section class="panel" id="{pid}-t" role="tabpanel" aria-labelledby="{pid}-t2" hidden>
    <p class="cover">{("<strong class=\"warn\">"+WARN+"</strong>") if UNVERIFIED(n) else ""}Превод само на прочетените откъси. Пропуските са отбелязани с […].</p>
    <ul class="frags">{"".join(frag_tr)}</ul>
  </section>
  <section class="panel" id="{pid}-n" role="tabpanel" aria-labelledby="{pid}-t3" hidden>
    <div class="notes">{notes}</div>
  </section>
</article>'''


import re as _re
def render_flow():
    fs=sorted(glob.glob(S+'/flow_[0-9]*.json'))
    if not fs: return ''
    N2={}
    for _nf in sorted(glob.glob(S+'/flow_notes2_*.json')):
        for _e in json.load(open(_nf,encoding='utf-8'))['entries']: N2.setdefault(_e['file'],[]).append(_e)
    IDX={}
    if os.path.exists(S+'/flow_notes_index.json'):
        for _e in json.load(open(S+'/flow_notes_index.json',encoding='utf-8'))['entries']: IDX[(_e['file'],_e['i'])]=(_e['type'],_e.get('folios',[]))
    import importlib.util as _iu
    _sp=_iu.spec_from_file_location('flowplain',S+'/flowplain.py'); _fp=_iu.module_from_spec(_sp); _sp.loader.exec_module(_fp)
    NOTES={}; NUM={}; PAGEOF={}; _c=0
    for _f in fs:
        _d=json.load(open(_f,encoding='utf-8')); _st=_f.split('flow_')[-1][:-5]
        if _st in N2: _L=[dict(e) for e in N2[_st]]
        else: _L=[dict(type=IDX.get((_st,_i),('спорен избор',[]))[0],text=_x,p=None,s=None,src=[_i]) for _i,_x in enumerate(_d.get('decisions',[]))]
        _pl=[_fp.plain(x) for x in _d['paragraphs']]
        def _key(e,_pl=_pl):
            if e.get('p') is None: return (1,0,0)
            return (0,e['p'],_pl[e['p']].find(e['s']))
        NOTES[_st]=[e for _,e in sorted(enumerate(_L),key=lambda t:(_key(t[1]),t[0]))]
        for _j in range(len(NOTES[_st])): _c+=1; NUM[(_st,_j)]=_c
    _warn=[]
    def nfmt(x):
        x=html.escape(x,quote=False)
        x=x.replace('&lt;v&gt;','\u27e8').replace('&lt;/v&gt;','\u27e9')
        for t_ in 'lu': x=x.replace('&lt;'+t_+'&gt;','').replace('&lt;/'+t_+'&gt;','')
        return x
    def pmbtn(n):
        return f'<button class="pm" id="fl{n:03d}" type="button" data-n="{n:03d}" aria-label="Страница {n}: увеличи снимката"><img loading="lazy" alt="Снимка на страница {n}" src="img/p{n:03d}.jpg"><span>л. {n}</span></button>'
    def conv(s,ns,anns=(),stem=''):
        toks=[]; st=None; ins=False
        for m in _re.finditer(r"@@(\d+)@@|<(/?)([vlu])>|([^<@]+)",s):
            if m.group(1): toks.append(('m',int(m.group(1))))
            elif m.group(3):
                close=bool(m.group(2)); t=m.group(3)
                if t=='v':
                    if not close: toks.append(('c','⟨',st,True,True)); ins=True
                    else: toks.append(('c','⟩',st,True,True)); ins=False
                else: st=None if close else t
            else:
                for ch in m.group(4): toks.append(('c',ch,st,ins,False))
        plain=''; mp=[]
        for ti,t in enumerate(toks):
            if t[0]!='c' or t[4]: continue
            ch=t[1]
            if ch.isspace():
                if not plain or plain[-1]==' ': continue
                ch=' '
            plain+=ch; mp.append(ti)
        marks=[set() for _ in toks]; ends={}
        for sn,ni,k in anns:
            ix=plain.find(sn) if sn else -1
            if ix<0: _warn.append((stem,ni,sn)); continue
            a_=mp[ix]; e_=mp[ix+len(sn)-1]
            _pg=None
            for _t in toks[:a_]:
                if _t[0]=='m': _pg=_t[1]
            if _pg is None and ns: _pg=ns[-1]
            PAGEOF[(stem,ni)]=_pg
            aid=f'a-{stem}-{ni}-{k}'
            for ti in range(a_,e_+1):
                if toks[ti][0]=='c': marks[ti].add(aid)
            ends.setdefault(e_,[]).append((ni,k))
        out=''; grp=[]; gkey=[None]
        def flush():
            nonlocal out,grp
            if not grp: return
            txt=html.escape(''.join(grp),quote=False); gk=gkey[0]; cls=[]
            if gk[0]=='l': cls.append('lk')
            elif gk[0]=='u': cls.append('un')
            if gk[1]: cls.append('ins')
            if gk[2]: cls.append('ann')
            if cls:
                da=(' data-ann="'+' '.join(gk[2])+'"') if gk[2] else ''
                out+=f'<span class="{" ".join(cls)}"{da}>{txt}</span>'
            else: out+=txt
            grp=[]; gkey[0]=None
        for ti,t in enumerate(toks):
            if t[0]=='m':
                flush(); ns.append(t[1]); out+=pmbtn(t[1]); continue
            key=(t[2],t[3],tuple(sorted(marks[ti])))
            if gkey[0] is not None and key!=gkey[0]: flush()
            gkey[0]=key; grp.append(t[1])
            if ti in ends:
                flush()
                for ni,k in ends[ti]:
                    n=NUM[(stem,ni)]
                    out+=f'<a class="anm" id="a-{stem}-{ni}-{k}" href="#n-{stem}-{ni}" data-note="n-{stem}-{ni}" aria-label="Бележка {n}">{n}</a>'
        flush()
        return out
    blocks=[]; ranges=[]

    _wre=_re.compile(r"[A-Za-zА-Яа-яЁё0-9\-]+")
    def fstats(paras):
        tot=v=l=u=0; st=None; ins=False; page=None; plain=''; insl=[]; cur=None
        for p in paras:
            for m in _re.finditer(r"@@(\d+)@@|<(/?)([vlu])>|([^<@]+)",p):
                if m.group(1): page=int(m.group(1))
                elif m.group(3):
                    close=bool(m.group(2)); t=m.group(3)
                    if t=='v':
                        if not close: ins=True; cur=[page,len(plain),None]
                        else: ins=False; cur[2]=len(plain); insl.append(cur)
                    else: st=None if close else t
                else:
                    w=len(_wre.findall(m.group(4))); tot+=w
                    if ins: v+=w
                    if st=='l': l+=w
                    elif st=='u': u+=w
                    plain+=m.group(4)
            plain+=' ¶ '
        ctx=[]
        for pg,a,bb in insl:
            ctx.append((pg,plain[max(0,a-55):a].lstrip(),plain[a:bb],plain[bb:bb+55].rstrip()))
        return tot,v,l,u,ctx
    infos=[]
    for bi,f in enumerate(fs):
        d=json.load(open(f,encoding='utf-8')); ns=[]
        caps=set(d.get('captions',[])); rubs=set(d.get('rubrics',[])); margs=set(d.get('margins',[]))
        bstem=f.split('flow_')[-1][:-5]; ANNP={}
        for _j,_e in enumerate(NOTES[bstem]):
            if _e.get('p') is not None: ANNP.setdefault(_e['p'],[]).append((_e['s'],_j,1))
        body=''
        for i,p in enumerate(d['paragraphs']):
            c=conv(p,ns,ANNP.get(i,[]),bstem); pre=''
            if i in caps or i in rubs or i in margs:
                _m=_re.search(r'<button class="pm".*?</button>',c)
                if _m: pre=_m.group(0); c=c.replace(pre,'',1)
            body+=pre
            if i in caps: body+='<p class="cap"><span class="capl">Надпис при миниатюра</span>'+c+'</p>'
            elif i in margs: body+='<p class="cap marg"><span class="capl">По-късна бележка в ръкописа</span>'+c+'</p>'
            elif i in rubs: body+='<p class="rub">'+c+'</p>'
            else: body+='<p>'+c+'</p>'
        lo,hi=min(ns),max(ns); ranges.append((lo,hi))
        _t,_v,_l,_u,_c=fstats(d['paragraphs']); infos.append(dict(stem=f.split('flow_')[-1][:-5],lo=lo,hi=hi,tot=_t,v=_v,l=_l,u=_u,ins=_c,caps=len(caps),rubs=len(rubs),margs=len(margs),dec=NOTES[bstem]))
        dec=''
        for _j,_e in enumerate(NOTES[bstem]):
            _lk=(f'<a class="toa" href="#a-{bstem}-{_j}-1">↗ в текста</a>' if _e.get('p') is not None else '<span class="rf">обща за блока</span>')
            dec+=f'<li id="n-{bstem}-{_j}"><span class="nn">{NUM[(bstem,_j)]}</span><span class="nt">{_e["type"]}</span>'+nfmt(_e['text'])+' '+_lk+'</li>'
        blocks.append(f'''<div class="flowblock" id="fb{lo:03d}"><h4 class="fbh">Л. {lo}–{hi}</h4><div class="flowtext">{body}</div><details class="flowdec"><summary>Бележки на редактора ({len(NOTES[bstem])}) към л. {lo}–{hi}</summary><ul>{dec}</ul></details></div>''')
    chipsf=''.join(f'<a href="#fb{lo:03d}" class="fchip">л. {lo}–{hi}</a>' for lo,hi in ranges)
    mr=[]
    for lo,hi in sorted(ranges):
        if mr and lo<=mr[-1][1]+1: mr[-1][1]=max(mr[-1][1],hi)
        else: mr.append([lo,hi])
    rtxt=', '.join(f'{lo}–{hi}' for lo,hi in mr)
    ndone=sum(hi-lo+1 for lo,hi in mr)

    def pct(x,t): return (f'{100.0*x/t:.1f}'.replace('.',',')+' %') if t else '0 %'
    TYPES=[('термин','Избор или изравняване на име, титла или термин, с гръцката дума зад избора.'),('шев','Как е слято изречение между две страници или партиди; отворени краища на блока; маркери на страници.'),('надпис','Как са отнесени подписите към миниатюри, рубриките на текста и бележките в полето.'),('пропуск','Добавен, запазен или неотбелязан пропуск […]; непрочетени места.'),('несъгласуваност','Несъгласуваност между откъси или с подпис, оставена в текста от изходния превод.'),('спорен избор','Стилистичен или смислов избор на редактора, който може да се оспори.'),('вмъкване','Бележка за добавена дума в ⟨скоби⟩.')]
    idxf=S+'/flow_notes_index.json'; idx={}
    if os.path.exists(idxf):
        for e in json.load(open(idxf,encoding='utf-8'))['entries']: idx[(e['file'],e['i'])]=(e['type'],e.get('folios',[]))
    def fol(fs_,lo,hi):
        own=[x for x in fs_ if lo<=x<=hi]; oth=[x for x in fs_ if not lo<=x<=hi]
        s='л. '+', '.join(str(x) for x in own) if own else f'л. {lo}–{hi}'
        if oth: s+=' (вж. и л. '+', '.join(str(x) for x in oth)+')'
        return s
    A=''; tt=[0,0,0,0,0,0,0,0]
    for x in infos:
        A+=f"<tr><th scope=\"row\"><a href=\"#fb{x['lo']:03d}\">л. {x['lo']}–{x['hi']}</a></th><td>{x['tot']}</td><td>{x['v']}</td><td>{pct(x['l'],x['tot'])}</td><td>{pct(x['u'],x['tot'])}</td><td>{x['caps']}</td><td>{x['rubs']}</td><td>{x['margs']}</td></tr>"
        for k,key in enumerate(['tot','v','l','u','caps','rubs','margs']): tt[k]+=x[key]
    A+=f"<tr class=\"tot\"><th scope=\"row\">Общо</th><td>{tt[0]}</td><td>{tt[1]}</td><td>{pct(tt[2],tt[0])}</td><td>{pct(tt[3],tt[0])}</td><td>{tt[4]}</td><td>{tt[5]}</td><td>{tt[6]}</td></tr>"
    tA='<div class="tbl"><table><caption>Обем и сигурност по блокове (изчислено автоматично от текста)</caption><thead><tr><th scope="col">Блок</th><th scope="col">Думи</th><th scope="col">Вмъкнати думи</th><th scope="col">Вероятно</th><th scope="col">Несигурно</th><th scope="col">Надписи</th><th scope="col">Рубрики</th><th scope="col">Бележки в полето</th></tr></thead><tbody>'+A+'</tbody></table></div>'
    notes_by={t:[] for t,_ in TYPES}; mat={}
    for x in infos:
        for j_,e in enumerate(x['dec']):
            t=e['type']; fl=[PAGEOF[(x['stem'],j_)]] if (e.get('p') is not None and PAGEOF.get((x['stem'],j_))) else []
            notes_by.setdefault(t,[]).append((x,fl,e['text'],j_,e.get('p') is not None)); mat[(x['stem'],t)]=mat.get((x['stem'],t),0)+1
    cols=[t for t,_ in TYPES]+(['некласифицирана'] if notes_by.get('некласифицирана') else [])
    B=''; ct={t:0 for t in cols}
    for x in infos:
        row=''; s=0
        for t in cols:
            n=mat.get((x['stem'],t),0); s+=n; ct[t]+=n; row+=f'<td>{n or "·"}</td>'
        B+=f"<tr><th scope=\"row\"><a href=\"#fb{x['lo']:03d}\">л. {x['lo']}–{x['hi']}</a></th>{row}<td>{s}</td></tr>"
    B+='<tr class="tot"><th scope="row">Общо</th>'+''.join(f'<td>{ct[t]}</td>' for t in cols)+f'<td>{sum(ct.values())}</td></tr>'
    tB='<div class="tbl"><table><caption>Бележки на редактора по вид и блок (брой записи)</caption><thead><tr><th scope="col">Блок</th>'+''.join(f'<th scope="col">{t}</th>' for t in cols)+'<th scope="col">Общо</th></tr></thead><tbody>'+B+'</tbody></table></div>'
    defs=''.join(f'<li><strong>{t}</strong>: {d_}</li>' for t,d_ in TYPES)
    det=''
    for t in cols:
        lst=notes_by.get(t,[])
        if not lst: continue
        li=''
        for x,fl,tx,i_,anch in lst:
            _lk=(f'<a class="toa" href="#a-{x['stem']}-{i_}-1">↗ в текста</a>' if anch else '')
            li+=f"<li><span class=\"nn\">{NUM[(x['stem'],i_)]}</span><span class=\"rf\"><a href=\"#fb{x['lo']:03d}\">{fol(fl,x['lo'],x['hi'])}</a></span> {nfmt(tx)} {_lk}</li>"
        det+=f'<details class="flowdec"><summary>{t} ({len(lst)})</summary><ul>{li}</ul></details>'
    allins=[(c,x) for x in infos for c in x['ins']]
    li=''.join(f"<li><span class=\"rf\"><a href=\"#fl{(c[0] or x['lo']):03d}\">л. {c[0]}</a></span> …{html.escape(c[1])}<span class=\"ins\">⟨{html.escape(c[2])}⟩</span>{html.escape(c[3])}…</li>" for c,x in allins)
    insdet=f'<details class="flowdec"><summary>Всички вмъквания ({len(allins)}; общо {tt[1]} думи)</summary><ul>{li}</ul></details>'
    spr=f'''<div class="refsec" id="spravka"><h4 class="fbh">Крайна справка</h4>
    <p class="cover">Таблицата за обема и сигурността е изчислена автоматично от текста. Всяка бележка на редактора е за едно място в текста и е сама за себе си; тук са същите бележки като под всеки блок, подредени по вид и лист. Бройките са по бележки, не по думи.</p>
    <details class="flowdec"><summary>Таблица: обем и сигурност по блокове</summary>{tA}</details>
    <details class="flowdec"><summary>Таблица: бележки на редактора по вид и блок</summary>{tB}</details>
    <details class="flowdec"><summary>Какво означават видовете</summary><ul>{defs}</ul></details>
    {insdet}{det}</div>'''
    return f'''
  <section class="flow" id="flow" lang="bg" hidden aria-labelledby="flowh">
    <div class="ftitle">
      <p class="fteye">Biblioteca Nacional de España · Vitr/26/2 · XII в.</p>
      <h3 class="fth" id="flowh">Обзор на историите</h3>
      <p class="ftauth">Йоан Скилица, куропалат и бивш велик друнгарий на Вигла</p>
      <p class="ftsub">Мадридският ръкопис · свързан български превод</p>
      <button class="pm ftimg" type="button" data-n="027" aria-label="Страница 27, заглавието на Синопсиса: увеличи снимката"><img loading="lazy" alt="Снимка на л. 27 от ръкописа с рамката на заглавието" src="img/p027.jpg"><span>заглавието в ръкописа, л. 27</span></button>
      <p class="ftmeta">Превод и заглаждане: Claude (Anthropic)<br>Преводът е направен от гръцкия текст на ръкописа; външните издания са ползвани само за сверка.</p>
      <p class="ftstat">Обхванати са л. {rtxt} – всичките {ndone} страници с текст на хрониката; л. 479–492 са празни.</p>
    </div>
    <p class="cover">Това е загладен вариант на моя превод от разделите „Превод“ на страниците. Заглаждането (слепване на изреченията през границите на страниците, единни имена и термини) е направено от Fable върху вече готовия превод, а не наново от ръкописа. Миниатюрите към страниците са при маркерите; щракване върху снимката я увеличава. В този изглед „л. N“ означава страница N – условния номер на изображението на сайта на BNE, а не лист на ръкописа; листът е посочен в изгледа „Страница по страница“. Л. 1–26 са листове преди хрониката и не са включени.</p>
    <p class="fchips">{chipsf}</p>
    <div class="flowkey" aria-label="Легенда">
      <span><span class="ins">⟨вмъкнато⟩</span> дума, която я няма в превода на страницата и е добавена при заглаждането</span>
      <span><span class="lk">вероятно</span> четено с колебание</span>
      <span><span class="un">несигурно</span> четено много несигурно</span>
      <span>[…] пропуск</span>
      <span><span class="capk">Надпис</span> заглавие, което се чете до миниатюра</span>
      <span><span class="capk mk">Бележка</span> по-късен почерк или бележка в полето</span>
      <span><span class="ann">отбелязано място</span><a class="anm" href="#fb027" onclick="return false">№</a> място, за което има бележка; номерът води към бележката, а „↗ в текста“ от бележката води обратно</span>
    </div>
    <p class="annrow"><button class="mbtn annt" id="lkt" type="button" aria-pressed="true" title="Пунктираното подчертаване е на думи, четени с колебание">Вероятен превод: подчертано</button><button class="mbtn annt" id="annt" type="button" aria-pressed="true">Бележките в текста: показани</button></p>
    <div class="ttsmsg" id="ttsmsg" role="status" aria-live="polite" hidden></div>
    {"".join(blocks)}
    {spr}
  </section>
  <dialog class="lb" id="lb" aria-label="Снимка на страница"><img id="lbimg" alt=""><div class="lbbar"><span id="lbcap"></span><span><button type="button" id="lbgo">Към страницата с преписа</button> <button type="button" id="lbx">Затвори</button></span></div></dialog>'''


chips = "".join(f'<a href="#p{p["n"]:03d}">{p["n"]:03d}</a>' for p in PAGES)
# Страниците 37–116 са били преработени във файлове pages_rev_*.py, които са изгубени при смяна на средата;
# готовият им HTML е запазен във frozen_pages.json (изваден от Версия 88) и се влага оттам.
FROZEN=json.load(open(S+'/frozen_pages.json',encoding='utf-8')) if os.path.exists(S+'/frozen_pages.json') and not glob.glob(S+'/pages_rev_*.py') else {}
pages_html = "\n".join(("\n"+FROZEN[str(p["n"])]) if str(p["n"]) in FROZEN else render_page(p) for p in PAGES)

TEMPLATE = open(f"{S}/template.html", encoding="utf-8").read()
INTRO=open(f"{S}/intro.html",encoding="utf-8").read()
ESPJS=open(S+"/esp/espeak_inline.js",encoding="utf-8").read(); ESPB=open(S+"/esp/espeak_data.b64",encoding="utf-8").read().strip()

def render_cont():
    import glob, json, re as _r, html as _h
    ws=lambda s:_r.sub(r'\s+',' ',s).strip()
    units=[]  # [bg, gr]
    for f in sorted(glob.glob('/home/claude/cont/bg_*.md')):
        nn=f[-5:-3]
        al=json.load(open(f'/home/claude/cont/al_{nn}.json',encoding='utf-8'))
        p=_r.split(r'\[PDF (\d+)\]',open(f,encoding='utf-8').read())
        for i in range(1,len(p),2):
            bgs=[ws(x) for x in _r.split(r'\n\s*\n',p[i+1]) if x.strip()]
            grs=[ws(x) for x in al[p[i]]]
            assert len(bgs)==len(grs),(nn,p[i])
            for k,(bg,gr) in enumerate(zip(bgs,grs)):
                if k==0 and units and units[-1][0].endswith('…') and bg.startswith('…'):
                    pb,pg=units[-1]
                    nb=pb[:-1].rstrip()+' '+bg[1:].lstrip()
                    ng=(pg[:-1]+gr) if pg.endswith('-') else (pg+' '+gr)
                    units[-1]=[nb,ng]
                else:
                    units.append([bg,gr])
    units[0][0]=_r.sub(r'^…\s*','',units[0][0])
    for u in units: u[0]=_r.sub(r' ([,.;:])',r'\1',u[0])
    for u in units: u[1]=_r.sub(r'(?<=\w)- (?=\w)','',u[1])
    assert not any('…' in _r.sub(r'⟨…⟩','',u[0]) for u in units), [u[0][:60] for u in units if '…' in _r.sub(r'⟨…⟩','',u[0])]
    def one(u):
        bg=_h.escape(u[0],quote=False).replace('(?)','<span class="q">(?)</span>')
        gr=_h.escape(u[1],quote=False)
        return '<div class="cpar"><p class="cgr" lang="grc">'+gr+'</p><p class="cbg">'+bg+'</p></div>'
    body='\n'.join(one(u) for u in units)
    head=('<div class="flow" id="cont" hidden>\n<h3 class="eh">Продължение на Хронографията на Йоан Скилица (1057–1079)</h3>\n'
      '<p class="flowdec">Този текст не е в Мадридския ръкопис. Хрониката на Скилица стига до 1057 г., но текстът на ръкописа прекъсва по-рано, при Константин IX Мономах (стр. 478), и краят ѝ не е запазен в него; тази част не е преведена тук. Продължението (1057–1079, от Исаак Комнин до възцаряването на Никифор Вотаниат) е запазено в други ръкописи. '
      'Гръцкият текст е по изданието на Е. Цолакис (Солун, 1968), както е препечатан в книгата на E. McGeer и J. Nesbitt, „Byzantium in the Time of Troubles“ (Brill, 2020). '
      'Българският превод е суров, направен от този гръцки текст; не е изглаждан. Минал е една независима проверка срещу гръцкия, а несигурните места са сверени с английския превод в същата книга само като контрола. '
      '⟨…⟩ са допълнения или пропуски, отбелязани от издателя; (?) е несигурен превод. Абзаците следват превода, не изданието.</p>\n'
      '<p class="contbar"><button class="mbtn" id="cgrbtn" type="button" aria-pressed="true">Гръцки текст</button></p>\n<div class="conttext">\n')
    return head+body+'\n</div>\n</div>'

out = TEMPLATE.replace("{{CHIPS}}", chips).replace("{{PAGES}}", pages_html).replace("{{INTRO}}", INTRO).replace("{{FLOW}}", render_flow()).replace("{{CONT}}", render_cont())
assert "</script" not in ESPJS
out = out.replace("{{ESPEAK_JS}}", ESPJS).replace("{{ESPEAK_B64}}", ESPB)
# Заглавията от първата версия („частичен“ препис) вече не отговарят на съдържанието: преписани са всички страници с текст.
out = out.replace('<h3>Мой препис (частичен)</h3>', '<h3>Мой препис</h3>').replace('Превод само на прочетените откъси. Пропуските са отбелязани с […].', 'Превод на прочетения текст. Непрочетените места са отбелязани с […].')
open(f"{S}/site/skylitzes.html", "w", encoding="utf-8").write(out)
print(len(out) / 1e6, "MB")
