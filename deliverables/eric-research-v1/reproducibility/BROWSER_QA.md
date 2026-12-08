# Browser verification

The final HTML was exercised in Chromium through a local HTTP address. It contains no external script/style/image resources and generated no external requests. Its calculations and downloads are client-side; opening the file directly requires no server.

Verified: phase population; linear/logit and dimensionless temperature controls; spinodal overlay; thermodynamic enthalpy/equilibrium overlay; model toggling; changed coordination; settings export/reset/import; CSV, SVG and PNG downloads; invalid negative energy rejection; entropy-difference diagnostic; 390-pixel layout without horizontal overflow; no runtime errors. Exported PNG and the desktop/mobile plots were visually inspected. See browser_validation.json and widget_validation.json.

To repeat manually, open widgets/index.html, change a parameter, select different models and tabs, export each format, save settings, reset, then load the saved settings. Compare the numeric fixtures with `node check_widget.cjs`. The widget has a coarser composition/temperature grid than the research report, as disclosed in the interface.
