from streamlit.testing.v1 import AppTest

def submit(tid, amount, hour, new, loc, recent, failed):
    a = AppTest.from_file("../app.py", default_timeout=30).run()
    a.text_input[0].set_value(tid)
    for box, v in zip(a.number_input, [amount, hour, recent, failed]):
        box.set_value(v)
    a.checkbox[0].set_value(new); a.checkbox[1].set_value(loc)
    a.button[0].click().run()
    print(tid, [s.value for s in a.success], [e.value[:40] for e in a.error],
          {m.label: m.value for m in a.metric})

import sys
if "down" in sys.argv:
    submit("TXN009", 500.0, 14, False, False, 1, 0)
else:
    submit("TXN001", 500.0, 14, False, False, 1, 0)
    submit("TXN002", 8000.0, 14, True, False, 2, 0)
    submit("TXN003", 45000.0, 2, True, True, 15, 3)
