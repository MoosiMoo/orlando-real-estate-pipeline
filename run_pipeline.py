import load_redfin
import validate
import yoy_report
import build_dashboard
import prepare_redfin

prepare_redfin.run()
load_redfin.run()

if validate.run():
    yoy_report.run()
    build_dashboard.run()
else:
    print("Validation failed. Report not run.")