#!/bin/zsh
# Mutation test: copy sim+data to a scratch folder, break one line at a time, run the whole suite. SURVIVED = no test notices.
# usage: 06_mutation_test.sh <repo room-acoustics> <empty scratch dir>
R="$1"; W="$2"; mkdir -p "$W/sim"; cp -R "$R/sim/soundroom" "$R/sim/tests" "$W/sim/"; cp -R "$R/data" "$W/"
"$R/sim/.venv/bin/python" - "$W" "$R/sim/.venv/bin/python" <<'P'
import os, subprocess, sys
W, py = sys.argv[1:]
M = [("baseline", "tmm.py", "", ""),
("fabric default sigma x10","config.py","sigma: float = Field(3e5","sigma: float = Field(3e6"),
("fabric Rs ignores thickness","config.py","self.sigma * self.thickness","self.sigma * 0.001"),
("fabric areal mass default 0.3->0.03","config.py","areal_mass: float = Field(0.3","areal_mass: float = Field(0.03"),
("fabric R and mass in series not parallel","tmm.py","(layer.Rs * jwm / (layer.Rs + jwm))","(layer.Rs + jwm)"),
("fabric dropped from stack","wall.py","if fab.thickness > 0 or fab.Rs:","if False:"),
("plate bending sign flipped","tmm.py","layer.m_s - layer.D","layer.m_s + layer.D"),
("plate bending dropped","tmm.py","layer.D * kx**4","0 * kx**4"),
("oblique kz ignores angle","tmm.py","kz = np.sqrt(k**2 - kx**2)","kz = np.sqrt(k**2 - 0*kx**2)"),
("Paris weight sin2t -> sin t","tmm.py","wgt = np.sin(2 * th)","wgt = np.sin(th)"),
("field limit 78->60 deg","config.py","Field(78.0","Field(60.0"),
("oblique air impedance 1/cos dropped in TL","tmm.py","Z0t = (air.Z0 / np.cos(theta))[None, :]\n    den","Z0t = (air.Z0 / np.cos(0*theta))[None, :]\n    den"),
("wool order reversed in build_layers","wall.py","enumerate(stack.layers)","enumerate(stack.layers[::-1])"),
("sigma exponent 1.53->1.40","materials.py","rho_bulk**1.53","rho_bulk**1.40"),
("sigma at 160 kg/m3 halved","materials.py","return 3.18e-9 * rho_bulk**1.53 / d_fibre**2","return 3.18e-9 * rho_bulk**1.53 / d_fibre**2 * (0.5 if rho_bulk > 120 else 1)"),
("Lambda'/Lambda 2->1","materials.py","lambda_ratio: float = 2.0","lambda_ratio: float = 1.0"),
("octave average returns first sample","statistical.py","out[i] = np.trapezoid(y[m], np.log(f[m])) / (np.log(f[m][-1]) - np.log(f[m][0])) if m.sum() > 1 else y[m][0]","out[i] = y[m][0]"),
("sigma-d warning threshold 6->60","wall.py","total_R > 6","total_R > 60"),
("fabric warning removed","wall.py","> 2.5:","> 1e9:"),
("transmitted energy x0.1","wall.py",'"transmitted": tau_f','"transmitted": (0.1*tau_f)'),
]
for n, f, a, b in M:
    p = f"{W}/sim/soundroom/{f}"; s = open(p).read(); assert a in s, n
    open(p, "w").write(s.replace(a, b, 1) if a else s)
    r = subprocess.run([py, "-B", "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", "tests"], cwd=f"{W}/sim", env={**os.environ, "PYTHONPATH": f"{W}/sim"}, capture_output=True, text=True)
    loc = subprocess.run([py, "-B", "-c", "import soundroom;print(soundroom.__file__)"], cwd=f"{W}/sim", env={**os.environ, "PYTHONPATH": f"{W}/sim"}, capture_output=True, text=True).stdout
    assert loc.startswith(W) or os.path.realpath(loc.strip()).startswith(os.path.realpath(W)), loc
    open(p, "w").write(s)
    hit = [l for l in r.stdout.splitlines() if l.startswith("FAILED")]
    print(("PASSED  " if not a and r.returncode==0 else "SURVIVED" if r.returncode==0 else "caught  "), n, "|", hit[0].split(" - ")[0] if hit else "", flush=True)
P
