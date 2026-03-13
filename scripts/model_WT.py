from modeller import *
from modeller.automodel import *

env = environ()
a = automodel(env,
              alnfile='ALDOA_WT_6XMH.ali',
              knowns='6XMH',
              sequence='ALDOA_WT',
              assess_methods=(assess.DOPE, assess.GA341))
a.starting_model = 1
a.ending_model = 3
a.make()