import json
from copy import deepcopy
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PHASE1 = ROOT / "phase1_scientist_thinking"
PHASE2 = ROOT / "phase2_thinking_patterns"
PHASE3 = ROOT / "phase3_rag_prototype"


NEW_CASES = [
    {
        "id": "curie_radioactivity_trace_isolation",
        "scientist": "Marie Curie",
        "field": "Radiochemistry",
        "source_type": "Nobel lecture and Nobel facts",
        "main_discovery": "Isolation and characterization of radium and polonium as new radioactive elements.",
        "thinking_pattern_name": "Signal-guided trace isolation",
        "what_was_discovered": "Curie treated radioactivity as an atomic property and used activity measurements to follow tiny amounts of unknown substances through chemical separations, leading to radium and polonium.",
        "how_it_was_discovered": "She noticed that some minerals were more radioactive than their uranium or thorium content could explain, then used repeated chemical separation plus radiation measurements to concentrate the unknown active material.",
        "turning_points": [
            "Measured uranium and thorium compounds and found radioactivity persisted through chemical and physical changes.",
            "Observed pitchblende and related minerals had excess activity beyond known radioactive elements.",
            "Hypothesized that the excess signal came from a small amount of a new highly radioactive substance.",
            "Followed activity through fractional chemical separations until radium and polonium could be distinguished.",
            "Used spectral evidence and atomic-weight measurements to establish radium as a chemical element.",
        ],
        "hypothesis": "If radioactivity is an atomic property, excess mineral activity can be used as a quantitative tracer for previously unknown elements.",
        "validation": [
            "Measure activity after each separation step.",
            "Check whether activity concentrates with a specific chemical fraction.",
            "Confirm new spectral lines as enrichment increases.",
            "Determine atomic weight and periodic-table placement.",
            "Show that radioactivity persists independent of chemical combination.",
        ],
        "agent_template": [
            "Detect signal excess beyond known components",
            "Treat the signal as a tracer",
            "Separate candidate fractions",
            "Measure after every separation",
            "Concentrate the causal component",
            "Confirm identity with independent evidence",
        ],
        "suitable_tasks": [
            "trace discovery",
            "analytical chemistry",
            "hidden component identification",
            "materials characterization",
        ],
        "sources": [
            "https://www.nobelprize.org/prizes/chemistry/1911/marie-curie/lecture/",
            "https://www.nobelprize.org/prizes/chemistry/1911/marie-curie/facts/",
        ],
    },
    {
        "id": "einstein_photoelectric_quantum_reframe",
        "scientist": "Albert Einstein",
        "field": "Theoretical physics",
        "source_type": "Nobel facts and Nobel lecture page",
        "main_discovery": "Law of the photoelectric effect through light quanta.",
        "thinking_pattern_name": "Anomaly-to-quantum reframing",
        "what_was_discovered": "Einstein explained the photoelectric effect by treating light as packets of fixed energy related to frequency, making sense of observations that wave intensity alone could not explain.",
        "how_it_was_discovered": "He reframed the conflict between observed electron emission thresholds and classical wave expectations by changing the representation of light energy.",
        "turning_points": [
            "Recognized that light intensity was not the decisive variable for electron liberation.",
            "Focused on the frequency threshold as the key discriminating observation.",
            "Adopted energy quanta as the explanatory unit.",
            "Derived a testable relationship between photon energy and emitted electron behavior.",
            "Connected the explanation to a broader theoretical shift toward quantum physics.",
        ],
        "hypothesis": "A puzzling threshold phenomenon can be resolved if the interacting entity is represented as discrete energy packets rather than a continuous wave alone.",
        "validation": [
            "Measure electron emission as a function of light frequency.",
            "Test the existence of a minimum threshold frequency.",
            "Compare kinetic energy predictions against observed stopping potentials.",
            "Check whether intensity changes electron count rather than emission threshold.",
        ],
        "agent_template": [
            "Identify a variable that violates classical expectation",
            "Find the threshold or discontinuity",
            "Change the representation of the causal entity",
            "Derive a quantitative prediction",
            "Compare with decisive measurements",
        ],
        "suitable_tasks": [
            "anomaly explanation",
            "theoretical reframing",
            "threshold phenomena",
            "mechanism clarification",
        ],
        "sources": [
            "https://www.nobelprize.org/prizes/physics/1921/einstein/facts/",
            "https://www.nobelprize.org/prizes/physics/1921/einstein/lecture/",
        ],
    },
    {
        "id": "mcclintock_mobile_elements_cytogenetic_pattern",
        "scientist": "Barbara McClintock",
        "field": "Genetics",
        "source_type": "Nobel facts and Nobel lecture page",
        "main_discovery": "Mobile genetic elements that can alter nearby gene activity.",
        "thinking_pattern_name": "Pattern-rich organism observation",
        "what_was_discovered": "McClintock showed that genetic elements can change position on chromosomes and that this movement can activate or inactivate nearby genes.",
        "how_it_was_discovered": "She combined detailed maize phenotype observation with chromosome-level cytogenetic analysis, treating irregular kernel color patterns as evidence of dynamic genome behavior rather than noise.",
        "turning_points": [
            "Tracked maize kernel color variation across generations.",
            "Linked visible hereditary traits to chromosome changes.",
            "Interpreted mutable loci as controlled genomic events.",
            "Proposed that genome structure responds to internal challenge.",
            "Maintained the explanation despite delayed community acceptance.",
        ],
        "hypothesis": "Unexpected phenotype mosaics can reveal active genome-level control mechanisms when traced across organismal, cellular, and chromosomal scales.",
        "validation": [
            "Follow inheritance patterns across generations.",
            "Connect phenotype changes to chromosome behavior.",
            "Test whether element movement changes nearby gene expression.",
            "Look for reversible or recurring mutation patterns.",
        ],
        "agent_template": [
            "Treat rich phenotype variation as data",
            "Track patterns across generations",
            "Map observations to physical substrate",
            "Infer dynamic control mechanism",
            "Validate reversibility or positional effects",
        ],
        "suitable_tasks": [
            "genetics",
            "developmental biology",
            "complex phenotype analysis",
            "multi-scale biological mechanisms",
        ],
        "sources": [
            "https://www.nobelprize.org/prizes/medicine/1983/mcclintock/facts/",
            "https://www.nobelprize.org/prizes/medicine/1983/mcclintock/lecture/",
        ],
    },
    {
        "id": "tu_artemisinin_tradition_to_active_compound",
        "scientist": "Tu Youyou",
        "field": "Medicinal chemistry",
        "source_type": "Nobel facts and Nobel lecture page",
        "main_discovery": "Artemisinin as a highly effective antimalarial therapy.",
        "thinking_pattern_name": "Historical knowledge to active mechanism",
        "what_was_discovered": "Tu Youyou identified sweet wormwood as a source of artemisinin, a compound that inhibits the malaria parasite and became the basis for life-saving therapies.",
        "how_it_was_discovered": "She screened traditional herbal knowledge under urgent biomedical constraints, then converted historical descriptions into extractable, testable chemical hypotheses.",
        "turning_points": [
            "Focused on malaria after existing therapies had become insufficient.",
            "Searched traditional medical texts and candidate herbs for leads.",
            "Selected sweet wormwood as a priority candidate.",
            "Adjusted extraction logic to preserve the active antimalarial substance.",
            "Validated artemisinin activity against malaria parasites.",
        ],
        "hypothesis": "Historical therapeutic knowledge can become modern drug discovery evidence when translated into controlled extraction, activity testing, and chemical isolation.",
        "validation": [
            "Screen candidate preparations for parasite inhibition.",
            "Vary extraction conditions to preserve activity.",
            "Isolate and characterize the active compound.",
            "Confirm therapeutic effect in biological and clinical settings.",
        ],
        "agent_template": [
            "Mine historical or empirical knowledge",
            "Convert descriptions into candidate mechanisms",
            "Design extraction or preparation tests",
            "Screen for functional activity",
            "Isolate active component",
            "Validate in disease-relevant assays",
        ],
        "suitable_tasks": [
            "drug discovery",
            "natural products",
            "traditional knowledge translation",
            "screening strategy",
        ],
        "sources": [
            "https://www.nobelprize.org/prizes/medicine/2015/tu/facts/",
            "https://www.nobelprize.org/prizes/medicine/2015/tu/lecture/",
        ],
    },
    {
        "id": "fleming_penicillin_contamination_clue",
        "scientist": "Alexander Fleming",
        "field": "Microbiology",
        "source_type": "Nobel facts",
        "main_discovery": "Penicillin and its antibacterial effect.",
        "thinking_pattern_name": "Contamination-as-clue discovery",
        "what_was_discovered": "Fleming observed that mold growing near bacterial cultures inhibited bacterial growth, leading to penicillin as a basis for antibacterial medicine.",
        "how_it_was_discovered": "He treated an accidental culture contamination as a meaningful biological interaction rather than discarding it as failed technique.",
        "turning_points": [
            "Observed mold growth in a bacterial culture dish.",
            "Noted a clear zone where bacterial growth was impeded near the mold.",
            "Inferred that the mold produced an antibacterial substance.",
            "Named the active substance penicillin.",
            "Connected a local observation to treatment of bacterial infections.",
        ],
        "hypothesis": "A contamination pattern can expose an antagonistic biological mechanism if the spatial relation between contaminant and target is systematic.",
        "validation": [
            "Repeat growth inhibition with mold-containing material.",
            "Separate the active substance from the mold.",
            "Test effect against multiple bacterial strains.",
            "Assess whether the effect is selective and reproducible.",
        ],
        "agent_template": [
            "Notice an accidental deviation",
            "Check whether the deviation has structure",
            "Infer the interaction mechanism",
            "Extract the causal factor",
            "Test reproducibility and scope",
        ],
        "suitable_tasks": [
            "microbiology",
            "unexpected observation",
            "natural product screening",
            "failure reinterpretation",
        ],
        "sources": [
            "https://www.nobelprize.org/prizes/medicine/1945/fleming/facts/",
        ],
    },
    {
        "id": "sanger_insulin_sequence_decomposition",
        "scientist": "Frederick Sanger",
        "field": "Biochemistry",
        "source_type": "Nobel facts",
        "main_discovery": "Amino acid sequence and chain linkage of insulin.",
        "thinking_pattern_name": "Molecular decomposition and ordering",
        "what_was_discovered": "Sanger determined the amino acid sequences in insulin's two chains and how they are linked, showing that proteins have defined chemical sequences.",
        "how_it_was_discovered": "He broke insulin into smaller fragments, separated them by electrophoresis and chromatography, and reconstructed the molecular order from overlapping evidence.",
        "turning_points": [
            "Selected insulin as a tractable but meaningful protein target.",
            "Used chemical cleavage to break the molecule into analyzable pieces.",
            "Separated fragments using electrophoresis and chromatography.",
            "Determined amino acid sequences in two chains.",
            "Established how the chains were linked together.",
        ],
        "hypothesis": "A complex biomolecule can be understood by decomposing it into fragments whose overlaps reconstruct a precise sequence and architecture.",
        "validation": [
            "Generate reproducible fragments with controlled cleavage.",
            "Separate and identify fragment composition.",
            "Use overlaps to reconstruct sequence order.",
            "Confirm linkage sites with independent chemical evidence.",
        ],
        "agent_template": [
            "Choose a representative complex molecule",
            "Break it into informative fragments",
            "Separate fragments cleanly",
            "Infer local order",
            "Assemble global structure from overlaps",
            "Validate linkages independently",
        ],
        "suitable_tasks": [
            "biochemistry",
            "protein analysis",
            "molecular structure",
            "sequence reconstruction",
        ],
        "sources": [
            "https://www.nobelprize.org/prizes/chemistry/1958/sanger/facts/",
        ],
    },
    {
        "id": "hodgkin_xray_structure_inference",
        "scientist": "Dorothy Crowfoot Hodgkin",
        "field": "Structural chemistry",
        "source_type": "Nobel facts",
        "main_discovery": "X-ray structure determination of important biochemical substances including penicillin and vitamin B12.",
        "thinking_pattern_name": "Indirect image-to-structure inference",
        "what_was_discovered": "Hodgkin used X-ray diffraction patterns, extensive calculations, and careful analysis to determine complex biochemical structures.",
        "how_it_was_discovered": "She converted indirect diffraction images into molecular structures by combining crystallographic measurement, computation, and chemical reasoning.",
        "turning_points": [
            "Used crystal diffraction images as indirect structural evidence.",
            "Worked on increasingly complex biochemical molecules.",
            "Determined the structure of penicillin in 1946.",
            "Solved vitamin B12 structure in 1956.",
            "Showed that indirect physical measurements could reveal biological molecular architecture.",
        ],
        "hypothesis": "A hidden molecular structure can be inferred from indirect measurement patterns if geometry, chemistry, and computation constrain the solution space.",
        "validation": [
            "Collect high-quality diffraction patterns.",
            "Use chemical constraints to limit possible structures.",
            "Run calculations to fit observed diffraction data.",
            "Check the inferred model against independent chemical knowledge.",
        ],
        "agent_template": [
            "Capture indirect measurement pattern",
            "Translate measurement into constraints",
            "Combine computation with domain chemistry",
            "Build candidate structure",
            "Validate against independent evidence",
        ],
        "suitable_tasks": [
            "structural biology",
            "molecular imaging",
            "inverse problems",
            "instrument-enabled discovery",
        ],
        "sources": [
            "https://www.nobelprize.org/prizes/chemistry/1964/hodgkin/facts/",
        ],
    },
    {
        "id": "higgs_mechanism_prediction_confirmation",
        "scientist": "Peter Higgs",
        "field": "Particle physics",
        "source_type": "Nobel facts",
        "main_discovery": "Theoretical mechanism explaining the origin of mass for subatomic particles, later confirmed by the Higgs particle.",
        "thinking_pattern_name": "Theory-predicted entity confirmation",
        "what_was_discovered": "Higgs proposed a mechanism implying a fundamental particle; decades later, ATLAS and CMS experiments at CERN confirmed the predicted particle.",
        "how_it_was_discovered": "He addressed a theoretical gap in how particles acquire mass by proposing a mechanism with a concrete experimental consequence.",
        "turning_points": [
            "Identified mass generation as a core gap in particle physics.",
            "Proposed a mechanism compatible with field-theoretic structure.",
            "Derived the implication of a new particle associated with the mechanism.",
            "Waited for experimental capability sufficient to test the prediction.",
            "Received confirmation through ATLAS and CMS observations at the Large Hadron Collider.",
        ],
        "hypothesis": "A theory that closes a deep consistency gap gains scientific force when it predicts a new entity that later experiments can search for directly.",
        "validation": [
            "Derive a specific predicted particle or signature.",
            "Define expected energy range and decay channels.",
            "Build experiments with sufficient sensitivity.",
            "Require independent confirmation from separate detectors.",
        ],
        "agent_template": [
            "Locate a theoretical consistency gap",
            "Propose a mechanism that closes it",
            "Derive a concrete observable consequence",
            "Specify search signatures",
            "Use independent experiments for confirmation",
        ],
        "suitable_tasks": [
            "theory building",
            "particle physics",
            "prediction-driven discovery",
            "large-scale experimental validation",
        ],
        "sources": [
            "https://www.nobelprize.org/prizes/physics/2013/higgs/facts/",
        ],
    },
]


NEW_PATTERNS = [
    {
        "id": "signal_guided_trace_isolation",
        "display_name": "Signal-Guided Trace Isolation",
        "chinese_name": "信号引导的微量成分分离",
        "one_sentence_definition": "把异常强、稳定或可量化的信号当作追踪器，用连续分离和独立验证找到隐藏成分。",
        "core_question": "Which hidden component follows the signal through every separation step?",
        "research_logic": [
            "先确认异常信号不是测量误差或已知成分导致。",
            "把信号作为定量追踪指标，而不是只依赖肉眼观察或先验分类。",
            "每完成一次分离就重新测量信号，判断目标成分进入了哪个部分。",
            "在高度富集后，用光谱、结构、化学或功能证据独立确认身份。",
        ],
        "input_signals": [
            "样品整体表现强于已知成分总和",
            "目标成分含量很低但有清晰可测信号",
            "需要从复杂混合物中找隐藏活性物质",
            "问题涉及放射性、催化活性、药物活性、光谱峰或微量杂质",
        ],
        "best_for": [
            "trace component discovery",
            "natural products",
            "analytical chemistry",
            "materials characterization",
        ],
        "avoid_when": [
            "the signal is not stable enough to track",
            "there is no independent way to confirm identity",
        ],
        "output_focus": [
            "excess signal",
            "separation plan",
            "tracking measurement",
            "independent confirmation",
        ],
        "output_schema": [
            "Signal anomaly",
            "Known components to rule out",
            "Separation and tracking strategy",
            "Candidate hidden component",
            "Independent confirmation evidence",
        ],
        "example_questions": [
            "What impurity causes this unusually high catalytic activity?",
            "How can we isolate the active compound in this plant extract?",
            "Which trace phase explains this unexpected photoluminescence peak?",
        ],
        "failure_modes": [
            "把不稳定噪声误当成可追踪信号",
            "分离过程改变了真正活性成分",
            "只看到信号富集，没有用独立方法确认身份",
        ],
        "critique_questions": [
            "信号是否随同一成分稳定迁移？",
            "有没有已知成分组合可以解释这个信号？",
            "最终身份能否被第二种方法确认？",
        ],
        "source_level": "deep_case",
        "source_scientists": ["Marie Curie"],
        "source_case_ids": ["curie_radioactivity_trace_isolation"],
        "pattern_steps": [
            "Detect signal excess beyond known components",
            "Treat the signal as a tracer",
            "Separate candidate fractions",
            "Measure after every separation",
            "Concentrate the causal component",
            "Confirm identity with independent evidence",
        ],
        "example_discovery": "Isolation and characterization of radium and polonium as new radioactive elements.",
        "source_urls": [
            "https://www.nobelprize.org/prizes/chemistry/1911/marie-curie/lecture/",
            "https://www.nobelprize.org/prizes/chemistry/1911/marie-curie/facts/",
        ],
    },
    {
        "id": "historical_knowledge_to_active_mechanism",
        "display_name": "Historical Knowledge to Active Mechanism",
        "chinese_name": "历史经验到活性机制转译",
        "one_sentence_definition": "把传统经验、旧文献或长期实践转化为可控候选物、实验条件和活性机制。",
        "core_question": "Which part of historical knowledge can be translated into a testable active mechanism?",
        "research_logic": [
            "先把历史经验拆成材料、制备条件、适应症和观察指标。",
            "保留经验线索，但用现代实验定义可测试变量。",
            "系统改变制备或提取条件，寻找活性保持或消失的边界。",
            "把有效经验进一步推进到活性成分、作用机制和标准化验证。",
        ],
        "input_signals": [
            "传统知识或旧文献中存在反复出现的有效线索",
            "现代问题缺少足够候选方向",
            "需要从经验配方转向活性物质或机制",
            "研究涉及天然产物、药物筛选、经验工程或历史实验记录",
        ],
        "best_for": [
            "natural product discovery",
            "drug screening",
            "traditional knowledge translation",
            "historical data mining",
        ],
        "avoid_when": [
            "historical claim cannot be operationalized",
            "ethical or safety constraints prevent testing",
        ],
        "output_focus": [
            "historical clue",
            "testable variable",
            "activity assay",
            "mechanistic validation",
        ],
        "output_schema": [
            "Historical clue",
            "Modern testable translation",
            "Candidate preparation or intervention",
            "Activity assay",
            "Mechanism and standardization plan",
        ],
        "example_questions": [
            "How can traditional plant knowledge guide antimalarial screening?",
            "Which old alloy processing recipe might reveal a modern materials mechanism?",
            "How can historical clinical observations become testable drug hypotheses?",
        ],
        "failure_modes": [
            "把传统说法直接当成机制结论",
            "忽略制备条件导致活性消失",
            "只验证经验有效性，没有推进到可复用机制",
        ],
        "critique_questions": [
            "历史线索中哪个变量最可能决定活性？",
            "活性是否能在现代标准化条件下复现？",
            "能否从经验效果走到明确机制？",
        ],
        "source_level": "deep_case",
        "source_scientists": ["Tu Youyou"],
        "source_case_ids": ["tu_artemisinin_tradition_to_active_compound"],
        "pattern_steps": [
            "Mine historical or empirical knowledge",
            "Convert descriptions into candidate mechanisms",
            "Design extraction or preparation tests",
            "Screen for functional activity",
            "Isolate active component",
            "Validate in disease-relevant assays",
        ],
        "example_discovery": "Artemisinin as a highly effective antimalarial therapy.",
        "source_urls": [
            "https://www.nobelprize.org/prizes/medicine/2015/tu/facts/",
            "https://www.nobelprize.org/prizes/medicine/2015/tu/lecture/",
        ],
    },
    {
        "id": "pattern_rich_organism_observation",
        "display_name": "Pattern-Rich Organism Observation",
        "chinese_name": "复杂表型模式追踪",
        "one_sentence_definition": "把复杂表型中的斑驳、突变、可逆变化或世代差异视作机制线索，跨尺度追踪到物理载体。",
        "core_question": "What hidden control mechanism explains the recurring phenotype pattern?",
        "research_logic": [
            "先记录复杂表型的空间、时间和世代模式。",
            "判断这些模式是否稳定、可遗传、可逆或与环境挑战相关。",
            "把宏观表型连接到细胞、染色体、分子或调控层面的载体。",
            "提出能解释多数变化的动态控制机制，并用追踪实验验证。",
        ],
        "input_signals": [
            "复杂生物表型看似噪声但反复出现",
            "突变、表达或发育结果存在空间斑块或世代差异",
            "需要连接表型、遗传和细胞物理结构",
            "研究对象是植物、动物、细胞群体或发育系统",
        ],
        "best_for": [
            "genetics",
            "developmental biology",
            "cell-state transitions",
            "multi-scale biological mechanisms",
        ],
        "avoid_when": [
            "phenotype variation is not measurable",
            "lineage or generational tracking is impossible",
        ],
        "output_focus": [
            "phenotype pattern",
            "tracking design",
            "physical or molecular substrate",
            "dynamic mechanism",
        ],
        "output_schema": [
            "Observed phenotype pattern",
            "Tracking across scale or generation",
            "Candidate substrate",
            "Mechanism hypothesis",
            "Validation with recurrence or reversibility",
        ],
        "example_questions": [
            "Why do some cell colonies switch states in a patterned way?",
            "How can mosaic plant phenotypes reveal genome regulation?",
            "What explains recurring developmental defects across generations?",
        ],
        "failure_modes": [
            "只描述表型，不追踪到机制载体",
            "把随机个体差异误认为调控机制",
            "缺少跨尺度验证，导致解释停留在故事层面",
        ],
        "critique_questions": [
            "这个表型模式是否可重复追踪？",
            "哪个物理或分子载体能承载这个变化？",
            "是否存在可逆性或位置效应证据？",
        ],
        "source_level": "deep_case",
        "source_scientists": ["Barbara McClintock"],
        "source_case_ids": ["mcclintock_mobile_elements_cytogenetic_pattern"],
        "pattern_steps": [
            "Treat rich phenotype variation as data",
            "Track patterns across generations",
            "Map observations to physical substrate",
            "Infer dynamic control mechanism",
            "Validate reversibility or positional effects",
        ],
        "example_discovery": "Mobile genetic elements that can alter nearby gene activity.",
        "source_urls": [
            "https://www.nobelprize.org/prizes/medicine/1983/mcclintock/facts/",
            "https://www.nobelprize.org/prizes/medicine/1983/mcclintock/lecture/",
        ],
    },
    {
        "id": "contamination_as_clue_discovery",
        "display_name": "Contamination-as-Clue Discovery",
        "chinese_name": "污染作为机制线索",
        "one_sentence_definition": "把失败、污染或意外偏差中有结构的部分保留下来，判断它是否暴露了真实相互作用。",
        "core_question": "Is the accident random noise, or does it reveal a reproducible interaction?",
        "research_logic": [
            "先区分无结构事故和有空间、时间或剂量关系的异常。",
            "围绕异常位置或条件寻找相互作用对象。",
            "把事故转化为可重复实验，而不是只记录一次偶然发现。",
            "提取或控制导致异常的因素，评估作用范围和选择性。",
        ],
        "input_signals": [
            "实验失败但失败结果呈现清晰结构",
            "污染物、边界条件或偶然处理改变了目标系统",
            "异常表现为空间抑制、局部增强、突变或选择性效应",
            "研究涉及微生物、细胞、材料老化或复杂实验流程",
        ],
        "best_for": [
            "unexpected observations",
            "microbiology",
            "failure analysis",
            "natural product screening",
        ],
        "avoid_when": [
            "the accident cannot be reconstructed",
            "the deviation has no measurable structure",
        ],
        "output_focus": [
            "structured accident",
            "interaction hypothesis",
            "reproduction protocol",
            "causal factor",
        ],
        "output_schema": [
            "Accidental observation",
            "Evidence of structure",
            "Interaction hypothesis",
            "Reproduction and control experiment",
            "Causal factor and scope",
        ],
        "example_questions": [
            "Why did a contaminated culture inhibit nearby growth?",
            "Can a failed synthesis reveal a stabilizing impurity?",
            "Which accidental processing step improved device lifetime?",
        ],
        "failure_modes": [
            "浪漫化偶然发现，忽略复现实验",
            "没有区分污染源和真正因果因素",
            "只关注结果，不研究相互作用边界",
        ],
        "critique_questions": [
            "异常是否有清晰空间或条件结构？",
            "能否故意重建这个事故？",
            "真正因果因素是污染物本身还是实验环境改变？",
        ],
        "source_level": "deep_case",
        "source_scientists": ["Alexander Fleming"],
        "source_case_ids": ["fleming_penicillin_contamination_clue"],
        "pattern_steps": [
            "Notice an accidental deviation",
            "Check whether the deviation has structure",
            "Infer the interaction mechanism",
            "Extract the causal factor",
            "Test reproducibility and scope",
        ],
        "example_discovery": "Penicillin and its antibacterial effect.",
        "source_urls": [
            "https://www.nobelprize.org/prizes/medicine/1945/fleming/facts/",
        ],
    },
    {
        "id": "molecular_decomposition_and_ordering",
        "display_name": "Molecular Decomposition and Ordering",
        "chinese_name": "分子拆解与序列重构",
        "one_sentence_definition": "把复杂分子拆成可识别片段，再用重叠关系、分离证据和独立验证重建整体结构。",
        "core_question": "How can local fragments be assembled into the global molecular order?",
        "research_logic": [
            "选择足够重要且可被拆解的复杂对象。",
            "用受控方法生成信息量高的片段。",
            "通过分离、鉴定和重叠关系建立局部顺序。",
            "用独立证据确认链连接、修饰或空间结构。",
        ],
        "input_signals": [
            "目标对象太复杂，无法直接整体解析",
            "可以稳定地产生片段、谱图、短序列或局部结构",
            "需要从局部证据重建全局顺序",
            "研究涉及蛋白、核酸、多糖、高分子或复杂材料单元",
        ],
        "best_for": [
            "protein analysis",
            "sequence reconstruction",
            "polymer chemistry",
            "biomolecular structure",
        ],
        "avoid_when": [
            "fragmentation is uncontrolled",
            "fragments cannot be linked by overlap or constraints",
        ],
        "output_focus": [
            "decomposition plan",
            "fragment identification",
            "ordering logic",
            "independent linkage validation",
        ],
        "output_schema": [
            "Target complex object",
            "Fragmentation strategy",
            "Separation and identification",
            "Assembly logic",
            "Independent validation",
        ],
        "example_questions": [
            "How can we infer a protein sequence from fragment data?",
            "How can polymer chain architecture be reconstructed from partial measurements?",
            "Which molecular fragments explain this natural product structure?",
        ],
        "failure_modes": [
            "碎片生成不可控，导致重构不唯一",
            "只靠局部相似性拼接，缺少重叠证据",
            "没有验证关键连接点",
        ],
        "critique_questions": [
            "片段是否覆盖了整个对象？",
            "重叠关系是否足以排除替代排序？",
            "关键连接是否有独立证据？",
        ],
        "source_level": "deep_case",
        "source_scientists": ["Frederick Sanger"],
        "source_case_ids": ["sanger_insulin_sequence_decomposition"],
        "pattern_steps": [
            "Choose a representative complex molecule",
            "Break it into informative fragments",
            "Separate fragments cleanly",
            "Infer local order",
            "Assemble global structure from overlaps",
            "Validate linkages independently",
        ],
        "example_discovery": "Amino acid sequence and chain linkage of insulin.",
        "source_urls": [
            "https://www.nobelprize.org/prizes/chemistry/1958/sanger/facts/",
        ],
    },
    {
        "id": "indirect_image_to_structure_inference",
        "display_name": "Indirect Image-to-Structure Inference",
        "chinese_name": "间接图像到结构推断",
        "one_sentence_definition": "从衍射、谱图、投影或其他间接图像中提取约束，结合计算和领域知识反推出隐藏结构。",
        "core_question": "What hidden structure best satisfies the indirect measurement constraints?",
        "research_logic": [
            "把间接测量结果转化为几何、能量、化学或统计约束。",
            "利用计算和领域知识缩小候选结构空间。",
            "反复比较候选结构与观测图样的匹配程度。",
            "用独立实验或化学合理性检查最终结构。",
        ],
        "input_signals": [
            "关键结构不能直接观察，只能看到衍射、谱图或投影",
            "有大量复杂图像或信号需要解释",
            "计算、成像和领域知识都不可或缺",
            "问题涉及结构生物学、材料相分析、医学影像或逆问题",
        ],
        "best_for": [
            "structural biology",
            "inverse problems",
            "molecular imaging",
            "materials phase identification",
        ],
        "avoid_when": [
            "indirect data are too sparse to constrain models",
            "there is no independent validation route",
        ],
        "output_focus": [
            "indirect measurement",
            "constraint extraction",
            "candidate structures",
            "validation route",
        ],
        "output_schema": [
            "Indirect data source",
            "Extracted constraints",
            "Candidate structure model",
            "Fit and uncertainty",
            "Independent validation",
        ],
        "example_questions": [
            "How can diffraction data reveal a complex molecule?",
            "What structure explains these cryo-EM density features?",
            "How can imaging projections reconstruct a hidden material phase?",
        ],
        "failure_modes": [
            "约束不足导致多个结构都能解释数据",
            "计算拟合很好但化学或物理上不合理",
            "缺少独立验证，容易过拟合图像",
        ],
        "critique_questions": [
            "间接数据提供了哪些硬约束？",
            "哪些候选结构同样可能？",
            "最终结构如何被独立验证？",
        ],
        "source_level": "deep_case",
        "source_scientists": ["Dorothy Crowfoot Hodgkin"],
        "source_case_ids": ["hodgkin_xray_structure_inference"],
        "pattern_steps": [
            "Capture indirect measurement pattern",
            "Translate measurement into constraints",
            "Combine computation with domain chemistry",
            "Build candidate structure",
            "Validate against independent evidence",
        ],
        "example_discovery": "X-ray structure determination of important biochemical substances including penicillin and vitamin B12.",
        "source_urls": [
            "https://www.nobelprize.org/prizes/chemistry/1964/hodgkin/facts/",
        ],
    },
]


SELECTION_RULES = [
    {
        "if_problem_contains": [
            "trace",
            "impurity",
            "active compound",
            "isolate",
            "fraction",
            "spectral line",
            "unknown component",
            "radioactivity",
            "微量",
            "杂质",
            "活性成分",
            "分离",
            "未知成分",
        ],
        "prefer_patterns": ["signal_guided_trace_isolation"],
    },
    {
        "if_problem_contains": [
            "traditional",
            "historical",
            "herbal",
            "natural product",
            "old literature",
            "artemisinin",
            "传统",
            "古籍",
            "草药",
            "天然产物",
            "历史经验",
        ],
        "prefer_patterns": ["historical_knowledge_to_active_mechanism"],
    },
    {
        "if_problem_contains": [
            "phenotype",
            "mosaic",
            "transposon",
            "chromosome",
            "developmental",
            "inheritance",
            "表型",
            "遗传",
            "染色体",
            "发育",
            "斑驳",
        ],
        "prefer_patterns": ["pattern_rich_organism_observation"],
    },
    {
        "if_problem_contains": [
            "contamination",
            "accidental",
            "mold",
            "unexpected inhibition",
            "failed culture",
            "污染",
            "偶然",
            "霉菌",
            "抑菌",
            "失败实验",
        ],
        "prefer_patterns": ["contamination_as_clue_discovery"],
    },
    {
        "if_problem_contains": [
            "sequence",
            "fragment",
            "protein structure",
            "amino acid",
            "peptide",
            "polymer",
            "序列",
            "片段",
            "蛋白结构",
            "氨基酸",
            "多肽",
            "高分子",
        ],
        "prefer_patterns": ["molecular_decomposition_and_ordering"],
    },
    {
        "if_problem_contains": [
            "x-ray",
            "diffraction",
            "crystal",
            "imaging",
            "inverse problem",
            "structure determination",
            "衍射",
            "晶体",
            "成像",
            "逆问题",
            "结构解析",
        ],
        "prefer_patterns": ["indirect_image_to_structure_inference"],
    },
]


QUERY_EXPANSIONS = {
    "artemisinin": ["malaria", "herbal", "extract", "active", "compound", "tu"],
    "malaria": ["artemisinin", "parasite", "herbal", "drug", "screening"],
    "penicillin": ["fleming", "mold", "bacteria", "inhibition", "contamination"],
    "mold": ["penicillin", "bacteria", "inhibition", "fleming"],
    "insulin": ["sanger", "protein", "sequence", "amino", "acid", "chain"],
    "sequence": ["fragment", "protein", "chain", "ordering", "sanger"],
    "diffraction": ["x-ray", "crystal", "structure", "hodgkin"],
    "crystal": ["x-ray", "diffraction", "structure", "molecule"],
    "radium": ["curie", "radioactivity", "trace", "isolation", "polonium"],
    "radioactivity": ["curie", "radium", "polonium", "trace", "signal"],
    "transposon": ["mcclintock", "gene", "chromosome", "mobile", "element"],
    "phenotype": ["pattern", "inheritance", "chromosome", "gene", "mcclintock"],
    "higgs": ["particle", "mass", "mechanism", "prediction", "cern"],
}


CHINESE_EXPANSIONS = {
    "青蒿素": ["malaria", "artemisinin", "herbal", "drug", "tu"],
    "疟疾": ["artemisinin", "parasite", "drug", "screening"],
    "青蒿": ["artemisinin", "herbal", "active", "compound"],
    "青霉素": ["penicillin", "fleming", "mold", "bacteria", "inhibition"],
    "霉菌": ["penicillin", "bacteria", "inhibition"],
    "胰岛素": ["insulin", "sanger", "protein", "sequence", "chain"],
    "蛋白序列": ["protein", "sequence", "fragment", "sanger"],
    "衍射": ["diffraction", "x-ray", "crystal", "structure"],
    "晶体": ["crystal", "x-ray", "diffraction", "structure"],
    "镭": ["radium", "curie", "radioactivity", "trace"],
    "放射性": ["radioactivity", "curie", "radium", "signal"],
    "转座子": ["transposon", "mcclintock", "chromosome", "gene"],
    "表型": ["phenotype", "inheritance", "chromosome", "pattern"],
}


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def upsert_by_id(items, additions):
    merged = {item["id"]: item for item in items}
    for item in additions:
        merged[item["id"]] = item
    original_ids = [item["id"] for item in items]
    result = [merged[item_id] for item_id in original_ids if item_id in merged]
    for item in additions:
        if item["id"] not in original_ids:
            result.append(item)
    return result


def build_prompt_template(pattern):
    return {
        "pattern_id": pattern["id"],
        "system_role": f"You are a research ideation assistant using the {pattern['display_name']} pattern.",
        "prompt_template": (
            "Research problem: {research_problem}\n\n"
            f"Use this thinking pattern: {pattern['display_name']} ({pattern['chinese_name']}).\n"
            f"Definition: {pattern['one_sentence_definition']}\n"
            f"Core question: {pattern['core_question']}\n\n"
            "Reasoning logic:\n"
            + "\n".join(f"- {item}" for item in pattern["research_logic"])
            + "\n\n"
            "Follow these steps:\n"
            + "\n".join(f"{i + 1}. {step}" for i, step in enumerate(pattern["pattern_steps"]))
            + "\n\nReturn:\n"
            + "\n".join(f"{i + 1}. {item}" for i, item in enumerate(pattern["output_schema"]))
            + "\n"
            f"{len(pattern['output_schema']) + 1}. Risks and failure modes\n"
            f"{len(pattern['output_schema']) + 2}. One sentence explaining how this pattern shaped the answer\n"
        ),
    }


def update_prompt_templates(patterns):
    prompts = load_json(PHASE2 / "prompt_templates.json")
    prompt_map = {item["pattern_id"]: item for item in prompts}
    for pattern in patterns:
        if pattern["id"] in {p["id"] for p in NEW_PATTERNS}:
            prompt_map[pattern["id"]] = build_prompt_template(pattern)
    result = []
    seen = set()
    for item in prompts:
        result.append(prompt_map[item["pattern_id"]])
        seen.add(item["pattern_id"])
    for pattern in patterns:
        if pattern["id"] not in seen:
            result.append(prompt_map.get(pattern["id"], build_prompt_template(pattern)))
    write_json(PHASE2 / "prompt_templates.json", result)


def update_selector(patterns):
    rules = load_json(PHASE2 / "pattern_selector_rules.json")
    existing = {tuple(rule["prefer_patterns"]): rule for rule in rules["selection_rules"]}
    for rule in SELECTION_RULES:
        existing[tuple(rule["prefer_patterns"])] = rule
    rules["selection_rules"] = list(existing.values())
    rules["fallback_patterns"] = [
        pattern_id
        for pattern_id in ["research_reasoning_case", "theory_model_construction", "first_principles_model_reconstruction"]
        if any(pattern["id"] == pattern_id for pattern in patterns)
    ]
    rules["available_pattern_ids"] = [pattern["id"] for pattern in patterns]
    write_json(PHASE2 / "pattern_selector_rules.json", rules)


def patch_retriever_expansions():
    path = PHASE3 / "simple_retriever.py"
    text = path.read_text(encoding="utf-8")
    marker = 'QUERY_EXPANSIONS = {\n'
    if '"artemisinin":' not in text:
        insert = "".join(f'    "{key}": {json.dumps(value, ensure_ascii=False)},\n' for key, value in QUERY_EXPANSIONS.items())
        text = text.replace(marker, marker + insert)
    marker = 'CHINESE_EXPANSIONS = {\n'
    if '"青蒿素":' not in text:
        insert = "".join(f'    "{key}": {json.dumps(value, ensure_ascii=False)},\n' for key, value in CHINESE_EXPANSIONS.items())
        text = text.replace(marker, marker + insert)
    path.write_text(text, encoding="utf-8")


def write_source_manifest():
    sources = []
    for case in NEW_CASES:
        sources.append(
            {
                "case_id": case["id"],
                "scientist": case["scientist"],
                "source_type": case["source_type"],
                "sources": case["sources"],
                "notes": "Structured from official NobelPrize.org facts or lecture pages; paraphrased for ScientistMind schema.",
            }
        )
    write_json(PHASE1 / "scientist_cases_source_audit.json", sources)

    lines = [
        "# ScientistMind data expansion source audit",
        "",
        "This file records the web sources used for the expanded deep scientist cases. The project data is paraphrased into the local schema rather than copied verbatim.",
        "",
        "| Case ID | Scientist | Source type | Sources |",
        "|---|---|---|---|",
    ]
    for item in sources:
        source_links = "<br>".join(item["sources"])
        lines.append(f"| `{item['case_id']}` | {item['scientist']} | {item['source_type']} | {source_links} |")
    (PHASE1 / "scientist_cases_source_audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def rebuild_rag_corpus():
    import subprocess
    import sys

    subprocess.run([sys.executable, str(PHASE3 / "build_rag_corpus.py")], cwd=ROOT, check=True)


def main():
    cases = load_json(PHASE1 / "scientist_cases.json")
    patterns = load_json(PHASE2 / "thinking_patterns.json")

    cases = upsert_by_id(cases, deepcopy(NEW_CASES))
    patterns = upsert_by_id(patterns, deepcopy(NEW_PATTERNS))

    write_json(PHASE1 / "scientist_cases.json", cases)
    write_json(PHASE2 / "thinking_patterns.json", patterns)
    update_prompt_templates(patterns)
    update_selector(patterns)
    patch_retriever_expansions()
    write_source_manifest()
    rebuild_rag_corpus()

    print(
        json.dumps(
            {
                "scientist_case_count": len(cases),
                "thinking_pattern_count": len(patterns),
                "new_case_count": len(NEW_CASES),
                "new_pattern_count": len(NEW_PATTERNS),
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
