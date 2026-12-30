from Bio import SeqIO
from io import StringIO
import pandas as pd
import plotly.express as px
from Bio.SeqUtils import ProtParamData
import streamlit as st
from Bio.SeqUtils.ProtParam import ProteinAnalysis

st.set_page_config(
    page_title="Protein Sequence Analyzer",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stApp {
        font-family: Arial, sans-serif;
    }

    [data-testid="stMetric"] {
        border: 1px solid rgba(128,128,128,0.25);
        padding: 18px;
        border-radius: 12px;
    }

    .stButton > button {
        border-radius: 8px;
        font-weight: 600;
    }

    .stDownloadButton > button {
        border-radius: 8px;
        width: 100%;
    }

    .block-container {
        padding-top: 2.5rem;
        max-width: 1400px;
    }
</style>
""", unsafe_allow_html=True)

with st.sidebar:

    st.title("ProteinLab")

    st.caption("Protein Characterization Toolkit")

    st.divider()

    st.subheader("Analysis Features")

    st.markdown("""
    - Physicochemical properties
    - Amino acid composition
    - Hydrophobicity profiling
    - FASTA file analysis
    - Downloadable reports
    """)

    st.divider()

    st.subheader("Technology Stack")

    st.markdown("""
    - Python
    - Biopython
    - Streamlit
    - Pandas
    - Plotly
    """)

    st.divider()

    st.subheader("Developer")

    st.write("Rajdeep Singh Kapkoti")

    st.caption("B.Tech Biotechnology | HBTU Kanpur")

    st.markdown(
        "[GitHub Profile](https://github.com/rajdeepkapkoti)"
    )

    st.divider()

    st.caption("Version 1.0.0")

st.title("Protein Sequence Analyzer")

st.caption("A computational tool for protein characterization")

st.divider()

input_method = st.radio(
    "Select input method",
    ["Enter Sequence", "Upload FASTA File"],
    horizontal=True
)

sequence = ""


if input_method == "Enter Sequence":

    examples = {
        "Custom Sequence": "",
        "Human Insulin A Chain": "GIVEQCCTSICSLYQLENYCN",
        "Human Insulin B Chain": "FVNQHLCGSHLVEALYLVCGERGFFYTPKT",
        "Test Peptide": "MAAAKKKGGG",
        "All 20 Amino Acids": "ACDEFGHIKLMNPQRSTVWY"
    }

    selected_example = st.selectbox(
        "Load an example sequence",
        list(examples.keys())
    )

    sequence = st.text_area(
        "Enter your protein sequence",
        value=examples[selected_example],
        height=150,
        key=f"sequence_{selected_example}",
        placeholder="Enter amino acid sequence here..."
    )



else:

    uploaded_file = st.file_uploader(
        "Upload a protein FASTA file",
        type=["fasta", "fa", "faa", "txt"]
    )

    if uploaded_file is not None:

        try:
            file_content = uploaded_file.getvalue().decode("utf-8")

            records = list(
                SeqIO.parse(StringIO(file_content), "fasta")
            )

            if records:

                selected_index = st.selectbox(
                    "Select protein sequence",
                    range(len(records)),
                    format_func=lambda i: records[i].description
                )

                selected_record = records[selected_index]

                sequence = str(selected_record.seq)

                st.success("FASTA file loaded successfully!")

                st.write("Protein ID:", selected_record.id)

                st.code(sequence)

            else:
                st.error("No valid FASTA records found.")

        except Exception as error:
            st.error(f"Unable to read FASTA file: {error}")

sequence = "".join(sequence.split()).upper()


amino_acids = "ACDEFGHIKLMNPQRSTVWY"

if "analyzed_sequence" not in st.session_state:
    st.session_state.analyzed_sequence = None

if st.button("Analyze Protein", type="primary"):
    st.session_state.analyzed_sequence = sequence

if st.session_state.analyzed_sequence is not None:

    sequence = st.session_state.analyzed_sequence

    st.caption("Results for the last submitted sequence.")


    if not sequence:
        st.warning("Please enter a protein sequence.")

    elif any(aa not in amino_acids for aa in sequence):
        st.error("Invalid amino acid characters detected.")

    else:
        protein = ProteinAnalysis(sequence)

        st.success("Protein analysis completed successfully!")
        st.subheader("Physicochemical Properties")

        with st.expander("Understanding Protein Properties"):
            st.markdown("""
            **Molecular Weight:** Calculated protein mass in Daltons.

            **Isoelectric Point (pI):** Estimated pH at zero net charge.

            **GRAVY Score:** Average protein hydrophobicity.

            **Instability Index:** Values below 40 indicate predicted stability.

            **Aromaticity:** Percentage of aromatic amino acid residues.

            These results are computational estimates.
            """)

        col1, col2, col3 = st.columns(3)


        col1.metric("Protein Length", f"{len(sequence)} aa")

        col2.metric(
            "Molecular Weight",
            f"{protein.molecular_weight():.2f} Da"
        )

        col3.metric(
            "Isoelectric Point",
            f"{protein.isoelectric_point():.2f}"
        )

        col4, col5, col6 = st.columns(3)

        col4.metric("GRAVY Score", f"{protein.gravy():.2f}")

        col5.metric(
            "Instability Index",
            f"{protein.instability_index():.2f}"
        )

        col6.metric(
            "Aromaticity",
            f"{protein.aromaticity() * 100:.2f}%"
        )

        st.divider()

        st.subheader("Protein Stability Prediction")

        if protein.instability_index() < 40:
            st.success("Predicted stable protein")
        else:
            st.warning("Predicted unstable protein")

        st.subheader("Amino Acid Composition")

        composition = protein.count_amino_acids()

        st.table({
            "Amino Acid": list(composition.keys()),
            "Count": list(composition.values()),
            "Percentage (%)": [
                round(count / len(sequence) * 100, 2)
                for count in composition.values()
            ]
        })
        st.divider()
        st.subheader("Amino Acid Visualization")

        df = pd.DataFrame({
            "Amino Acid": list(composition.keys()),
            "Count": list(composition.values())
        })

        df["Percentage"] = df["Count"] / len(sequence) * 100

        chart1, chart2 = st.columns(2)

        with chart1:
            fig_bar = px.bar(
                df,
                x="Amino Acid",
                y="Count",
                color="Count",
                color_continuous_scale="Teal",
                title="Amino Acid Composition"
            )

            st.plotly_chart(fig_bar, use_container_width=True)

        with chart2:
            fig_pie = px.pie(
                df[df["Count"] > 0],
                names="Amino Acid",
                values="Count",
                hole=0.45,
                title="Amino Acid Distribution"
            )

            st.plotly_chart(fig_pie, use_container_width=True)

        st.divider()
        st.subheader("Hydrophobicity Profile")

        hydro_df = pd.DataFrame({
            "Position": range(1, len(sequence) + 1),
            "Amino Acid": list(sequence),
            "Hydrophobicity": [
                ProtParamData.kd[aa] for aa in sequence
            ]
        })

        fig_hydro = px.line(
            hydro_df,
            x="Position",
            y="Hydrophobicity",
            hover_data=["Amino Acid"],
            markers=True,
            title="Kyte-Doolittle Hydrophobicity Profile"
        )

        fig_hydro.add_hline(y=0, line_dash="dash")

        st.plotly_chart(fig_hydro, use_container_width=True)

        st.caption(
            "Positive values indicate hydrophobic residues; "
            "negative values indicate hydrophilic residues. "
            "This graph shows individual residue scores."
        )

        st.divider()
        st.subheader("Download Analysis Reports")

        reduced, oxidized = protein.molar_extinction_coefficient()

        report = f"""
PROTEIN SEQUENCE ANALYSIS REPORT
================================

Protein Sequence:
{sequence}

PHYSICOCHEMICAL PROPERTIES
-------------------------
Protein Length: {len(sequence)} aa
Molecular Weight: {protein.molecular_weight():.2f} Da
Isoelectric Point: {protein.isoelectric_point():.2f}
GRAVY Score: {protein.gravy():.2f}
Instability Index: {protein.instability_index():.2f}
Aromaticity: {protein.aromaticity() * 100:.2f}%
Extinction Coefficient (Reduced): {reduced} M^-1 cm^-1
Extinction Coefficient (Oxidized): {oxidized} M^-1 cm^-1

AMINO ACID COMPOSITION
----------------------
"""

        for aa, count in composition.items():
            percentage = count / len(sequence) * 100
            report += f"{aa}: {count} ({percentage:.2f}%)\n"

        report += """
================================
Developed by Rajdeep Singh Kapkoti
HBTU Kanpur

Results are sequence-based calculations
and predictions, not experimental measurements.
"""

        download1, download2, download3 = st.columns(3)

        with download1:
            st.download_button(
                label="Download Protein Report",
                data=report,
                file_name="protein_analysis_report.txt",
                mime="text/plain"
            )

        with download2:
            st.download_button(
                label="Download Composition CSV",
                data=df.to_csv(index=False),
                file_name="amino_acid_composition.csv",
                mime="text/csv"
            )

        with download3:
            st.download_button(
                label="Download Hydrophobicity CSV",
                data=hydro_df.to_csv(index=False),
                file_name="hydrophobicity_profile.csv",
                mime="text/csv"
            )


st.divider()

st.caption(
    "Developed by Rajdeep Singh Kapkoti | "
    "Biotechnology Undergraduate, HBTU Kanpur"
)

st.caption("For educational and research exploration purposes only.")
