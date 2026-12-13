# Test results: ten questions on `sample_study_doc.pdf`

**9/10 passed.** Abstention rule: top-3 passages must cover at least 60% of the question's idf-weighted terms and the best passage at least 40%.

| # | Question | Expected | Decision | Cited pages | Coverage (top-3 / best) | Pass |
|---|---|---|---|---|---|---|
| 1 | What is the overall chemical equation for photosynthesis? | answer on p.1 | answered | 1 | 1.0 / 0.643 | PASS |
| 2 | Where in the chloroplast do the light-dependent reactions take place, and what do they produce? | answer on p.2 | answered | 2, 3 | 1.0 / 0.773 | PASS |
| 3 | What is photolysis and what does it release? | answer on p.2 | answered | 2, 6 | 1.0 / 1.0 | PASS |
| 4 | Which enzyme fixes carbon dioxide in the Calvin cycle, and what does it attach CO2 to? | answer on p.3 | answered | 3, 5 | 1.0 / 0.671 | PASS |
| 5 | How many turns of the Calvin cycle are needed to make one glucose molecule? | answer on p.3 | answered | 3 | 1.0 / 0.861 | PASS |
| 6 | What happens to photosynthesis above about 40 degrees Celsius? | answer on p.4 | answered | 4 | 0.724 / 0.724 | PASS |
| 7 | How do CAM plants reduce water loss? | answer on p.5 | abstained | - | 0.578 / 0.308 | FAIL |
| 8 | Does the oxygen released in photosynthesis come from water or from carbon dioxide? | answer on p.2/6 | answered | 4, 6 | 1.0 / 1.0 | PASS |
| 9 | Who discovered the Calvin cycle and in what year? | abstain | abstained | - | 0.233 / 0.233 | PASS |
| 10 | How many chloroplasts are in a typical spinach leaf cell? | abstain | abstained | - | 0.444 / 0.275 | PASS |

## Q1. What is the overall chemical equation for photosynthesis?

*Expected:* answer on p.1  
*Checks:* retrieval_hit=yes, cited_page_correct=yes, answer_has_keywords=yes

**Retrieval results (top 3 passages)**

1. page 1, BM25 5.373: The overall equation for photosynthesis is: 6CO2 + 6H2O + light energy yields C6H12O6 + 6O2. In words, six molecules of carbon dioxide and six molecules of water are converted into one molecule of glucose and six molecules of oxygen. The process has two sta...
2. page 1, BM25 4.868: The stroma is the fluid-filled space inside the chloroplast, and thylakoids are flattened membrane sacs stacked into structures called grana. The overall equation for photosynthesis is: 6CO2 + 6H2O + light energy yields C6H12O6 + 6O2. In words, six molecule...
3. page 1, BM25 4.625: Photosynthesis: A Study Guide 1. Overview and Key Terms. Photosynthesis is the process by which autotrophs convert light energy into chemical energy stored in glucose. Autotrophs include plants, algae, and some bacteria.

**Answer:** Photosynthesis is the process by which autotrophs convert light energy into chemical energy stored in glucose. [p.1] The overall equation for photosynthesis is: 6CO2 + 6H2O + light energy yields C6H12O6 + 6O2. [p.1]  
**Source pages:** 1

## Q2. Where in the chloroplast do the light-dependent reactions take place, and what do they produce?

*Expected:* answer on p.2  
*Checks:* retrieval_hit=yes, cited_page_correct=yes, answer_has_keywords=yes

**Retrieval results (top 3 passages)**

1. page 3, BM25 12.779: 3. The Calvin Cycle. The Calvin cycle, also called the light-independent reactions, takes place in the stroma of the chloroplast. It does not use light directly, but it depends on the ATP and NADPH supplied by the light-dependent reactions.
2. page 2, BM25 9.23: 2. The Light-Dependent Reactions. The light-dependent reactions occur in the thylakoid membranes of the chloroplast. They need light, water, and the electron carrier NADP+.
3. page 2, BM25 7.559: At Photosystem I, light re-energizes the electrons, which are finally passed to NADP+ to form NADPH. In summary, the light-dependent reactions produce three things: ATP, NADPH, and oxygen gas. The oxygen is released through the stomata, while ATP and NADPH ...

**Answer:** The light-dependent reactions occur in the thylakoid membranes of the chloroplast. [p.2] In summary, the light-dependent reactions produce three things: ATP, NADPH, and oxygen gas. [p.2] The Calvin cycle, also called the light-independent reactions, takes place in the stroma of the chloroplast. [p.3]  
**Source pages:** 2, 3

## Q3. What is photolysis and what does it release?

*Expected:* answer on p.2  
*Checks:* retrieval_hit=yes, cited_page_correct=yes, answer_has_keywords=yes

**Retrieval results (top 3 passages)**

1. page 2, BM25 3.797: They need light, water, and the electron carrier NADP+. Chlorophyll in Photosystem II absorbs light and uses the energy to split water molecules, a process called photolysis. Photolysis releases oxygen as a by-product, along with electrons and hydrogen ions.
2. page 2, BM25 3.182: Photolysis releases oxygen as a by-product, along with electrons and hydrogen ions. Electrons then move along an electron transport chain between Photosystem II and Photosystem I. The energy released pumps hydrogen ions into the thylakoid space, and the res...
3. page 6, BM25 2.72: Photosynthesis stores energy in glucose and releases oxygen, whereas cellular respiration, which occurs in the mitochondria, breaks glucose down and releases energy as ATP while consuming oxygen. The products of one process are the reactants of the other. R...

**Answer:** Chlorophyll in Photosystem II absorbs light and uses the energy to split water molecules, a process called photolysis. [p.2] Photolysis releases oxygen as a by-product, along with electrons and hydrogen ions. [p.2] Review checklist: (a) name the two stages and where each occurs; (b) state the inputs and outputs of each stage; (c) explain why photolysis is needed; (d) describe how RuBisCO fixes carbon; (e) compare C3, C4, and CAM plants. [p.6]  
**Source pages:** 2, 6

## Q4. Which enzyme fixes carbon dioxide in the Calvin cycle, and what does it attach CO2 to?

*Expected:* answer on p.3  
*Checks:* retrieval_hit=yes, cited_page_correct=yes, answer_has_keywords=yes

**Retrieval results (top 3 passages)**

1. page 5, BM25 8.122: CO2 is first fixed into a four-carbon compound by the enzyme PEP carboxylase in mesophyll cells. The four-carbon compound is then moved to bundle sheath cells, where CO2 is released and the Calvin cycle operates at a high CO2 concentration. CAM plants, such...
2. page 3, BM25 7.457: It does not use light directly, but it depends on the ATP and NADPH supplied by the light-dependent reactions. The cycle has three phases: carbon fixation, reduction, and regeneration. In carbon fixation, the enzyme RuBisCO attaches carbon dioxide to a five...
3. page 3, BM25 7.055: In carbon fixation, the enzyme RuBisCO attaches carbon dioxide to a five-carbon sugar called RuBP. The unstable six-carbon product splits immediately into two molecules of 3-phosphoglycerate (3-PGA). RuBisCO is considered the most abundant enzyme on Earth.

**Answer:** In carbon fixation, the enzyme RuBisCO attaches carbon dioxide to a five-carbon sugar called RuBP. [p.3] CO2 is first fixed into a four-carbon compound by the enzyme PEP carboxylase in mesophyll cells. [p.5] The four-carbon compound is then moved to bundle sheath cells, where CO2 is released and the Calvin cycle operates at a high CO2 concentration. [p.5]  
**Source pages:** 3, 5

## Q5. How many turns of the Calvin cycle are needed to make one glucose molecule?

*Expected:* answer on p.3  
*Checks:* retrieval_hit=yes, cited_page_correct=yes, answer_has_keywords=yes

**Retrieval results (top 3 passages)**

1. page 3, BM25 11.365: In the regeneration phase, most of the G3P is used, with more ATP, to rebuild RuBP so the cycle can continue. For every three molecules of CO2 that enter the cycle, one molecule of G3P exits as net output. Two G3P molecules are needed to build one glucose m...
2. page 1, BM25 6.561: The overall equation for photosynthesis is: 6CO2 + 6H2O + light energy yields C6H12O6 + 6O2. In words, six molecules of carbon dioxide and six molecules of water are converted into one molecule of glucose and six molecules of oxygen. The process has two sta...
3. page 5, BM25 4.167: 5. C3, C4, and CAM Plants. Most plants, including wheat, rice, and soybeans, are C3 plants. They fix CO2 directly with RuBisCO in the Calvin cycle, and the first stable product is the three-carbon molecule 3-PGA.

**Answer:** Two G3P molecules are needed to build one glucose molecule, so six turns of the cycle are required per glucose. [p.3]  
**Source pages:** 3

## Q6. What happens to photosynthesis above about 40 degrees Celsius?

*Expected:* answer on p.4  
*Checks:* retrieval_hit=yes, cited_page_correct=yes, answer_has_keywords=yes

**Retrieval results (top 3 passages)**

1. page 4, BM25 12.504: Normal atmospheric CO2 is about 0.04 percent. Temperature: photosynthesis is controlled by enzymes, so the rate increases with temperature up to an optimum of roughly 25 to 35 degrees Celsius for many temperate plants. Above about 40 degrees Celsius, enzyme...
2. page 4, BM25 10.504: Above about 40 degrees Celsius, enzymes such as RuBisCO begin to denature and the rate drops sharply. Water availability: a water shortage causes stomata to close, which cuts off the carbon dioxide supply and reduces photosynthesis. The factor in shortest s...
3. page 1, BM25 1.187: Photosynthesis: A Study Guide 1. Overview and Key Terms. Photosynthesis is the process by which autotrophs convert light energy into chemical energy stored in glucose. Autotrophs include plants, algae, and some bacteria.

**Answer:** Above about 40 degrees Celsius, enzymes such as RuBisCO begin to denature and the rate drops sharply. [p.4]  
**Source pages:** 4

## Q7. How do CAM plants reduce water loss?

*Expected:* answer on p.5  
*Checks:* retrieval_hit=yes, cited_page_correct=NO, answer_has_keywords=NO

**Retrieval results (top 3 passages)**

1. page 5, BM25 3.93: This wasteful process is called photorespiration, and it reduces the efficiency of photosynthesis. C4 plants, such as maize (corn) and sugarcane, reduce photorespiration through a spatial separation. CO2 is first fixed into a four-carbon compound by the enz...
2. page 5, BM25 3.724: CAM plants, such as cacti and pineapple, use a temporal separation. They open their stomata at night to take in CO2 and store it as an organic acid called malate. During the day the stomata stay closed to save water, and the stored CO2 is released to feed t...
3. page 5, BM25 3.526: 5. C3, C4, and CAM Plants. Most plants, including wheat, rice, and soybeans, are C3 plants. They fix CO2 directly with RuBisCO in the Calvin cycle, and the first stable product is the three-carbon molecule 3-PGA.

**Answer:** I could not find this in the document  
**Source pages:** none

## Q8. Does the oxygen released in photosynthesis come from water or from carbon dioxide?

*Expected:* answer on p.2/6  
*Checks:* retrieval_hit=yes, cited_page_correct=yes, answer_has_keywords=yes

**Retrieval results (top 3 passages)**

1. page 4, BM25 5.897: Water availability: a water shortage causes stomata to close, which cuts off the carbon dioxide supply and reduces photosynthesis. The factor in shortest supply at any moment is called the limiting factor. In the laboratory, the rate can be measured by coun...
2. page 6, BM25 5.87: Exam tips: always state the location, thylakoid membrane or stroma, when describing a stage. Remember that the oxygen released in photosynthesis comes from water, not from carbon dioxide. Draw a labelled diagram of the chloroplast, and practise writing the ...
3. page 6, BM25 5.207: Review checklist: (a) name the two stages and where each occurs; (b) state the inputs and outputs of each stage; (c) explain why photolysis is needed; (d) describe how RuBisCO fixes carbon; (e) compare C3, C4, and CAM plants. Exam tips: always state the loc...

**Answer:** Water availability: a water shortage causes stomata to close, which cuts off the carbon dioxide supply and reduces photosynthesis. [p.4] Remember that the oxygen released in photosynthesis comes from water, not from carbon dioxide. [p.6]  
**Source pages:** 4, 6

## Q9. Who discovered the Calvin cycle and in what year?

*Expected:* abstain  
*Checks:* abstained=yes

**Retrieval results (top 3 passages)**

1. page 3, BM25 3.861: 3. The Calvin Cycle. The Calvin cycle, also called the light-independent reactions, takes place in the stroma of the chloroplast. It does not use light directly, but it depends on the ATP and NADPH supplied by the light-dependent reactions.
2. page 5, BM25 2.659: 5. C3, C4, and CAM Plants. Most plants, including wheat, rice, and soybeans, are C3 plants. They fix CO2 directly with RuBisCO in the Calvin cycle, and the first stable product is the three-carbon molecule 3-PGA.
3. page 5, BM25 2.617: They open their stomata at night to take in CO2 and store it as an organic acid called malate. During the day the stomata stay closed to save water, and the stored CO2 is released to feed the Calvin cycle. CAM is an adaptation to very dry environments.

**Answer:** I could not find this in the document  
**Source pages:** none

## Q10. How many chloroplasts are in a typical spinach leaf cell?

*Expected:* abstain  
*Checks:* abstained=yes

**Retrieval results (top 3 passages)**

1. page 1, BM25 3.688: Chlorophyll is the green pigment that absorbs light, mainly in the blue and red wavelengths, and reflects green light. Stomata are small pores on the leaf surface that let carbon dioxide enter and oxygen leave. The stroma is the fluid-filled space inside th...
2. page 5, BM25 3.482: CO2 is first fixed into a four-carbon compound by the enzyme PEP carboxylase in mesophyll cells. The four-carbon compound is then moved to bundle sheath cells, where CO2 is released and the Calvin cycle operates at a high CO2 concentration. CAM plants, such...
3. page 5, BM25 2.593: This wasteful process is called photorespiration, and it reduces the efficiency of photosynthesis. C4 plants, such as maize (corn) and sugarcane, reduce photorespiration through a spatial separation. CO2 is first fixed into a four-carbon compound by the enz...

**Answer:** I could not find this in the document  
**Source pages:** none
