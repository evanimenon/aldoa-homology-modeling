import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from modeller import *
from modeller.scripts import complete_pdb

env = environ()
env.libs.topology.read(file='$(LIB)/top_heav.lib')
env.libs.parameters.read(file='$(LIB)/par.lib')

def get_profile(pdb_file, code):
    mdl = complete_pdb(env, pdb_file)
    s = selection(mdl)
    s.assess_dope(output='ENERGY_PROFILE NO_REPORT',
                  file=code+'.profile',
                  normalize_profile=True, smoothing_window=15)
    return code + '.profile'

files = {
    'Template1': '6XMH.pdb',
    'Template2': '6XMO.pdb',
    'Template3': '1ALD.pdb',
    'Best WT':   'ALDOA_WT.B99990003.pdb',
    'Best MT':   'ALDOA_MT.B99990003.pdb',
}

profiles = {}
for label, f in files.items():
    code = label.replace(' ','_')
    profiles[label] = get_profile(f, code)

def read_profile(filename):
    res, score = [], []
    with open(filename) as fh:
        for line in fh:
            if line.startswith('#'): continue
            parts = line.split()
            if len(parts) >= 2:
                try: res.append(int(parts[0])); score.append(float(parts[-1]))
                except: pass
    return res, score

fig, ax = plt.subplots(figsize=(10,5))
colors = {'Template1':'#F4A460','Template2':'#20B2AA','Template3':'#9370DB','Best WT':'black'}
styles = {'Template1':'--','Template2':'--','Template3':'--','Best WT':'-'}
for label in ['Template1','Template2','Template3','Best WT']:
    r, s = read_profile(profiles[label])
    ax.plot(r, s, styles[label], color=colors[label], label=label, linewidth=1.5 if label=='Best WT' else 0.9)
ax.set_xlabel('Residue Number'); ax.set_ylabel('DOPE Score')
ax.set_title('DOPE Score Profile: Templates vs Best WT Model')
ax.legend(); plt.tight_layout()
plt.savefig('dope_templates_vs_WT.png', dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(10,5))
mt_colors = {'Template1':'#F4A460','Template2':'#20B2AA','Template3':'#9370DB','Best MT':'red'}
mt_styles = {'Template1':'--','Template2':'--','Template3':'--','Best MT':'-'}
for label in ['Template1','Template2','Template3','Best MT']:
    key = 'Best MT' if label == 'Best MT' else label
    r, s = read_profile(profiles[key])
    ax.plot(r, s, mt_styles[label], color=mt_colors[label], label=label, linewidth=1.5 if label=='Best MT' else 0.9)
ax.set_xlabel('Residue Number'); ax.set_ylabel('DOPE Score')
ax.set_title('DOPE Score Profile: Templates vs Best MT Model')
ax.legend(); plt.tight_layout()
plt.savefig('dope_templates_vs_MT.png', dpi=150)
plt.close()
print('Done')
