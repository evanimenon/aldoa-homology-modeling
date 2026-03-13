from modeller import *

env = environ()
aln = alignment(env)

mdl = model(env, file='6XMH', model_segment=('FIRST:A','LAST:A'))
aln.append_model(mdl, align_codes='6XMH', atom_files='6XMH.pdb')
aln.append(file='ALDOA_WT.fasta', align_codes='ALDOA_WT', alignment_format='FASTA')
aln.align2d()
aln.write(file='ALDOA_WT_6XMH.ali', alignment_format='PIR')
