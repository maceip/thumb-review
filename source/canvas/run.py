import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
gen.build(sys.argv[1:] or None)
