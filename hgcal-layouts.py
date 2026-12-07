def hgcallayout(i, p, *rows): i["HGCAL/Layouts/" + p] = DQMItem(layout=rows)

########### define varialbles for frequently used strings #############
hgcallink = "   >>> <a href=https://hgcaldocs.web.cern.ch/RawDataHandling/dqm_sysval/>Description</a>"
quality = "summary of module status"
summary = "wafer map for hgcal"
digis = "digis information"

tb_modules = [
    'ML_F3WC_IH0197', 'ML_F3WC_IH0196', 'ML_F3WC_IH0198', 'ML_F3WC_IH0190',
    'ML_F3WC_IH0192', 'ML_F3WC_IH0191', 'ML_F3WC_IH0194', 'ML_F3WC_IH0182',
    'ML_F3WC_IH0180', 'ML_F3WC_IH0199', 'ML_NA',          'ML_NA'
]

# Layout configurations for DQM GUI with placeholders: {layer}, {module}
# Format: (gui_display_path, dqm_histogram_path)
# GUI path determines folder hierarchy under the "Layouts" button on the GUI

LAYERS    = [25, 26]
ENDCAPS   = ["Minus"]
CASSETTES = [1,2,3,4,5,6]

# Titles must stay in sync with hgcal_workspace() in workspaces-online.py.
# The endcap must be part of the title itself (not a subfolder), because the
# quick collection names entries by the last path component only.
cassette_layout = []
for endcap in ENDCAPS:
    for layer in LAYERS:
        base_DAQ = f"HGCAL/EndCap_{endcap}/Layer_{layer}"
        base_TPG = f"HGCAL/Trigger/Endcap_{endcap}/Layer_{layer}"

        # Modules in a layer
        cassette_layout.append(
            (f"Average ADC per module - {endcap} - Layer {layer}",
             f"{base_DAQ}/module_avgadc_layer_{layer}")
        )

        # Cassette-level
        for cassette in CASSETTES:
            cassette_base_DAQ = f"{base_DAQ}/Cassette_{cassette}"
            cassette_base_TPG = f"{base_TPG}/Cassette_{cassette}"
            cassette_layout += [
                (f"ADC - {endcap} - Layer {layer} - Cassette {cassette}",
                 f"{cassette_base_DAQ}/hex_avgadc_layer_{layer}"),

                (f"CM ADC - {endcap} - Layer {layer} - Cassette {cassette}",
                 f"{cassette_base_DAQ}/hex_avgcm_layer_{layer}"),

                (f"Noise - {endcap} - Layer {layer} - Cassette {cassette}",
                 f"{cassette_base_DAQ}/hex_stdadc_layer_{layer}"),

                (f"ECON-D quality - {endcap} - Layer {layer} - Cassette {cassette}",
                 f"{cassette_base_DAQ}/econdQualityCassette_{cassette}"),

                (f"BX0_energy - {endcap} - Layer {layer} - Cassette {cassette}",
                 f"{cassette_base_TPG}/BX0_energy"),

                (f"ECON-T quality - {endcap} - Layer {layer} - Cassette {cassette}",
                 f"{cassette_base_TPG}/econtQualityCassette_{cassette}"),
            ]

### "HGCAL/EventInfo/iRun"

################### Links to TOP Summary Histograms #################################

#------------------------------------------------------------------------------------------------------------------------
# Example syntax to add one plot under ADC layout folder:
#
# hgcallayout(dqmitems, "ADC/Layer 1: Average ADC",
#           [{ 'path': "HGCAL/EndCap_Minus/Layer_1/Cassette_1/hex_avgadc_layer_1", 'description': quality + hgcallink }])
#------------------------------------------------------------------------------------------------------------------------

for title, path in cassette_layout:
    hgcallayout(dqmitems, title, [{'path': path, 'description': quality + hgcallink}])
