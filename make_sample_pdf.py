"""Generate the sample study document (a 6-page, text-based PDF).

Usage:  python make_sample_pdf.py [output.pdf]
"""
import sys

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer

OUT = sys.argv[1] if len(sys.argv) > 1 else "sample_study_doc.pdf"

PAGES = [
    (
        "Photosynthesis: A Study Guide",
        "1. Overview and Key Terms",
        [
            "Photosynthesis is the process by which autotrophs convert light energy into "
            "chemical energy stored in glucose. Autotrophs include plants, algae, and some "
            "bacteria. In plants, photosynthesis takes place mainly in the leaves, inside "
            "organelles called chloroplasts.",
            "Chlorophyll is the green pigment that absorbs light, mainly in the blue and red "
            "wavelengths, and reflects green light. Stomata are small pores on the leaf surface "
            "that let carbon dioxide enter and oxygen leave. The stroma is the fluid-filled "
            "space inside the chloroplast, and thylakoids are flattened membrane sacs stacked "
            "into structures called grana.",
            "The overall equation for photosynthesis is: 6CO2 + 6H2O + light energy yields "
            "C6H12O6 + 6O2. In words, six molecules of carbon dioxide and six molecules of "
            "water are converted into one molecule of glucose and six molecules of oxygen. "
            "The process has two stages: the light-dependent reactions and the Calvin cycle.",
        ],
    ),
    (
        None,
        "2. The Light-Dependent Reactions",
        [
            "The light-dependent reactions occur in the thylakoid membranes of the chloroplast. "
            "They need light, water, and the electron carrier NADP+. Chlorophyll in Photosystem "
            "II absorbs light and uses the energy to split water molecules, a process called "
            "photolysis. Photolysis releases oxygen as a by-product, along with electrons and "
            "hydrogen ions.",
            "Electrons then move along an electron transport chain between Photosystem II and "
            "Photosystem I. The energy released pumps hydrogen ions into the thylakoid space, and "
            "the resulting gradient drives ATP synthase to make ATP. This method of making ATP "
            "is called photophosphorylation. At Photosystem I, light re-energizes the electrons, "
            "which are finally passed to NADP+ to form NADPH.",
            "In summary, the light-dependent reactions produce three things: ATP, NADPH, and "
            "oxygen gas. The oxygen is released through the stomata, while ATP and NADPH are "
            "used in the next stage.",
        ],
    ),
    (
        None,
        "3. The Calvin Cycle",
        [
            "The Calvin cycle, also called the light-independent reactions, takes place in the "
            "stroma of the chloroplast. It does not use light directly, but it depends on the "
            "ATP and NADPH supplied by the light-dependent reactions. The cycle has three "
            "phases: carbon fixation, reduction, and regeneration.",
            "In carbon fixation, the enzyme RuBisCO attaches carbon dioxide to a five-carbon "
            "sugar called RuBP. The unstable six-carbon product splits immediately into two "
            "molecules of 3-phosphoglycerate (3-PGA). RuBisCO is considered the most abundant "
            "enzyme on Earth.",
            "In the reduction phase, ATP and NADPH are used to convert 3-PGA into "
            "glyceraldehyde-3-phosphate (G3P). In the regeneration phase, most of the G3P is "
            "used, with more ATP, to rebuild RuBP so the cycle can continue. For every three "
            "molecules of CO2 that enter the cycle, one molecule of G3P exits as net output. "
            "Two G3P molecules are needed to build one glucose molecule, so six turns of the "
            "cycle are required per glucose.",
        ],
    ),
    (
        None,
        "4. Factors That Affect the Rate of Photosynthesis",
        [
            "Several environmental factors limit the rate of photosynthesis. Light intensity: "
            "as light intensity rises, the rate increases until it reaches a plateau, because "
            "another factor becomes limiting. Carbon dioxide concentration: the rate rises with "
            "CO2 concentration up to a saturation point. Normal atmospheric CO2 is about 0.04 "
            "percent.",
            "Temperature: photosynthesis is controlled by enzymes, so the rate increases with "
            "temperature up to an optimum of roughly 25 to 35 degrees Celsius for many temperate "
            "plants. Above about 40 degrees Celsius, enzymes such as RuBisCO begin to denature "
            "and the rate drops sharply. Water availability: a water shortage causes stomata to "
            "close, which cuts off the carbon dioxide supply and reduces photosynthesis.",
            "The factor in shortest supply at any moment is called the limiting factor. In the "
            "laboratory, the rate can be measured by counting the oxygen bubbles released by "
            "pondweed (Elodea) per minute, or by measuring the volume of oxygen collected.",
        ],
    ),
    (
        None,
        "5. C3, C4, and CAM Plants",
        [
            "Most plants, including wheat, rice, and soybeans, are C3 plants. They fix CO2 "
            "directly with RuBisCO in the Calvin cycle, and the first stable product is the "
            "three-carbon molecule 3-PGA. In hot, dry weather C3 plants close their stomata, "
            "oxygen builds up inside the leaf, and RuBisCO begins to bind oxygen instead of CO2. "
            "This wasteful process is called photorespiration, and it reduces the efficiency of "
            "photosynthesis.",
            "C4 plants, such as maize (corn) and sugarcane, reduce photorespiration through a "
            "spatial separation. CO2 is first fixed into a four-carbon compound by the enzyme "
            "PEP carboxylase in mesophyll cells. The four-carbon compound is then moved to "
            "bundle sheath cells, where CO2 is released and the Calvin cycle operates at a high "
            "CO2 concentration.",
            "CAM plants, such as cacti and pineapple, use a temporal separation. They open their "
            "stomata at night to take in CO2 and store it as an organic acid called malate. "
            "During the day the stomata stay closed to save water, and the stored CO2 is "
            "released to feed the Calvin cycle. CAM is an adaptation to very dry environments.",
        ],
    ),
    (
        None,
        "6. Review and Exam Tips",
        [
            "Photosynthesis and cellular respiration are complementary processes. Photosynthesis "
            "stores energy in glucose and releases oxygen, whereas cellular respiration, which "
            "occurs in the mitochondria, breaks glucose down and releases energy as ATP while "
            "consuming oxygen. The products of one process are the reactants of the other.",
            "Review checklist: (a) name the two stages and where each occurs; (b) state the "
            "inputs and outputs of each stage; (c) explain why photolysis is needed; "
            "(d) describe how RuBisCO fixes carbon; (e) compare C3, C4, and CAM plants.",
            "Exam tips: always state the location, thylakoid membrane or stroma, when describing "
            "a stage. Remember that the oxygen released in photosynthesis comes from water, not "
            "from carbon dioxide. Draw a labelled diagram of the chloroplast, and practise "
            "writing the balanced equation from memory.",
        ],
    ),
]


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 9)
    canvas.drawString(2 * cm, 1.2 * cm, "Photosynthesis Study Guide")
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Page {doc.page}")
    canvas.restoreState()


def main():
    ss = getSampleStyleSheet()
    title = ParagraphStyle("T", parent=ss["Title"], fontSize=22, spaceAfter=14)
    h = ParagraphStyle("H", parent=ss["Heading2"], fontSize=15, spaceAfter=8)
    body = ParagraphStyle("B", parent=ss["BodyText"], fontSize=11.5, leading=17, spaceAfter=10)

    story = []
    for i, (doc_title, heading, paras) in enumerate(PAGES):
        if i:
            story.append(PageBreak())
        if doc_title:
            story.append(Paragraph(doc_title, title))
            story.append(Spacer(1, 6))
        story.append(Paragraph(heading, h))
        for p in paras:
            story.append(Paragraph(p, body))

    SimpleDocTemplate(OUT, pagesize=A4, leftMargin=2.2 * cm, rightMargin=2.2 * cm,
                      topMargin=2.2 * cm, bottomMargin=2.2 * cm,
                      title="Photosynthesis Study Guide").build(
        story, onFirstPage=footer, onLaterPages=footer)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
