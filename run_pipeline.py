import load_redfin
import validate
import yoy_report

load_redfin.run()
if validate.run():
    yoy_report.run()
else:
    print("Validation failed. Report not run.")