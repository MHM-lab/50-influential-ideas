# ---------------------------------------------------------------------------
# COURSE SETTINGS: edit this file, then run  python3 build.py
# Everything on the course page comes from here. Text is plain; use **bold** and *italic* for emphasis.
# Keep the page about organisation and readings: do not give away lecture content or quiz answers.
# ---------------------------------------------------------------------------

SLUG = '50-influential-ideas'                    # web address: https://mhm-lab.github.io/<SLUG>/
TEACHING_ID = 'fifty-ideas'                      # the course's id on the lab Teaching page
SESSION_WORD = 'Lecture'                         # reading IDs become L1·C1

TITLE = 'Landmark Ideas in Neuroscience, Psychology & Machine Learning'
SUBTITLE = 'Three fields, fourteen ideas, one question: which ideas changed how we study the mind?'
LEAD = ('Each lecture takes one idea that shaped how we study the brain and mind, and reads it through the papers '
        'that introduced or tested it.')
META = 'Summer term · Thursdays, 12:15–13:45 · Friedrich Schiller University Jena · taught by Thomas Wolfers'
HERO_FIGURE = False

# Key facts shown as four boxes under the title: (label, value)
FACTS = [
    ('Lectures', '14, one idea each'),
    ('Format', '40 min · 10 min break · 40 min'),
    ('Preparation', 'Read the two core papers'),
    ('Assessment', 'Only if you need credit points: pass or fail, based on participation and one critical reflection'),
]

# About the course: a short paragraph and what students can do by the end.
ABOUT = ('About **eight ideas come from neuroscience, three from psychology and three from machine learning**. '
         'Each lecture traces one idea from its **origin**, through its **impact**, to its **influence** across the '
         'three fields, and ends with papers worth questioning. Lectures and readings are updated regularly.')
OUTCOMES = [
    'trace an influential idea from its origin to its influence across neuroscience, psychology and machine learning',
    'read a landmark paper critically: its claim, its evidence, its method and the alternatives',
    'connect ideas across fields, for example prediction in brains and in machines',
    'judge which ideas have held up and which have been revised',
]

# Threads that run through several lectures: (name, lecture numbers, one line)
THREADS = [
    ('Prediction', [6, 7, 11, 12, 13], 'from unconscious inference to next-word prediction.'),
    ('Learning from error', [6, 7, 10, 11], 'prediction errors teach brains and machines.'),
    ('Individuals, not averages', [2, 8, 9], 'from heritability to a chart for every brain.'),
    ('Structure, dynamics, function', [3, 4, 5], 'from asymmetry and wiring to activity over time.'),
    ('Mind and experience', [1, 13, 14], 'what drives us, what it is like, how to train it.'),
]

# Session format. FORMAT_TEXT is shown above the time bar; each block is (minutes, label).
FORMAT_TITLE = 'How the lectures work'
FORMAT_TEXT = 'Every lecture runs **2 × 40 minutes with a 10-minute break**:'
BLOCKS = [(40, 'First half'), (10, 'Break'), (40, 'Second half')]
FORMAT_STEPS = []
FORMAT_NOTE = 'Slides are shown in the sessions and are not published online.'

# Assessment: (component, what it involves)
ASSESSMENT_INTRO = ('Everyone is welcome to attend without being assessed, for example out of interest. If you need the course '
                    'for your studies and want **credit points**, you are assessed as **pass or fail** (no numerical grade), based on:')
ASSESSMENT = [
    ('Active participation', 'Contributing to the discussions across the semester'),
    ('Critical reflection', 'An in-depth written reflection on one research paper, guided by the five questions below'),
]
ASSESSMENT_NOTE = 'Length, deadline and submission details are announced in the first session.'

# Extra sections (shown after Assessment, in this order): how to prepare, and the guide to the critical reflection.
PREPARE = {
    'id': 'prepare',
    'title': 'How to prepare',
    'pill': 'Prepare',
    'in': 'format',
    'text': 'Besides the two core papers for each lecture:',
    'items': [
        '**For the reflection:** choose your paper early. The optional readings are a good place to look.',
        '**Bring questions:** the second half of each lecture ends with a discussion.',
    ],
}
REFLECTION = {
    'id': 'reflection',
    'title': 'Critical reflection',
    'pill': 'Reflection',
    'in': 'assessment',
    'text': 'Choose one paper from any core or optional list, ideally one you find debatable, and evaluate it with five questions:',
    'table_head': ('Question', 'Ask'),
    'table': [
        ('1 · Claim', 'What exactly does the paper claim?'),
        ('2 · Evidence', 'What data support the claim, and how strong are they?'),
        ('3 · Method', 'Does the design justify the claim?'),
        ('4 · Alternatives', 'What else could explain the result?'),
        ('5 · Legacy', 'What changed because of it, and has it held up?'),
    ],
    'after': ('A strong reflection argues rather than summarises: it connects the paper to at least one other idea '
              'from the course, uses later work (replications, revisions), and ends with your own verdict.'),
}
EXTRAS = [PREPARE, REFLECTION]

READINGS_INTRO = ('Each lecture lists its guiding question and its readings. **Core** readings (two per lecture) are '
                  'for everyone, before the session. **Optional** readings go deeper and suit the critical reflection.')
READING_ID_USE = 'Use them to refer to papers in class and in your reflection.'

# Speaker: (first name, last name, role in the lab, photo file in photos/, short bio or '' for none)
SPEAKERS = {
    'Thomas': ('Thomas', 'Wolfers', 'Principal Investigator', 'thomas.jpg', ''),
}
SPEAKERS_INTRO = ('All lectures are given by Thomas Wolfers, head of the [Laboratory for Mental Health Mapping]'
                  '(https://mhm-lab.github.io/people/), Friedrich Schiller University Jena.')

# Fields. TAGS colours each lecture by its field.
TAG_LABEL = 'Field'
TAGS = {'Psychology': '#a5420f', 'Neuroscience': '#3f6a2b', 'Machine learning': '#3e4c5e'}

# Parts and lectures. Each lecture: title, tag (a key of TAGS), core and optional readings.
# A reading: (citation, title, journal, link, note). Leave the link '' to search Google Scholar; the note is optional.
# Optional per lecture: short='label for the structure overview', sub='subtitle', question='guiding question'.
PARTS = [
    ('What Drives Us', [
        dict(title="Maslow's Hierarchy of Needs", question='Do human needs really come in a fixed order, and where did the pyramid come from?', tag='Psychology',
             core=[('Maslow (1943)', 'A theory of human motivation', 'Psychological Review', '', 'Proposes that human motivation is organised as a hierarchy of needs.'),
                   ('Bridgman et al. (2019)', "Who built Maslow's pyramid? A history of the creation of management studies' most famous symbol", 'Academy of Management Learning & Education', '', 'Traces how Maslow’s theory became the pyramid of management textbooks.')],
             opt=[('Wahba & Bridwell (1976)', 'Maslow reconsidered: a review of research on the need hierarchy theory', 'Organizational Behavior and Human Performance', ''),
                  ('Kenrick et al. (2010)', 'Renovating the pyramid of needs', 'Perspectives on Psychological Science', ''),
                  ('Tay & Diener (2011)', 'Needs and subjective well-being around the world', 'Journal of Personality and Social Psychology', '')]),
        dict(title='Nature versus Nurture', question='How much of how people differ comes from genes, and what does heritability actually mean?', tag='Psychology',
             core=[('Bouchard et al. (1990)', 'Sources of human psychological differences: the Minnesota Study of Twins Reared Apart', 'Science', '', 'Compares identical twins raised apart and together to separate genes from environment.'),
                   ('Polderman et al. (2015)', 'Meta-analysis of the heritability of human traits based on fifty years of twin studies', 'Nature Genetics', '', 'Pools 2,748 twin studies, 14.5 million twin pairs, to estimate heritability across 17,804 traits.')],
             opt=[('Caspi et al. (2003)', 'Influence of life stress on depression: moderation by a polymorphism in the 5-HTT gene', 'Science', ''),
                  ('Plomin et al. (2016)', 'Top 10 replicated findings from behavioral genetics', 'Perspectives on Psychological Science', ''),
                  ('Border et al. (2019)', 'No support for historic candidate gene or candidate gene-by-interaction hypotheses for major depression', 'American Journal of Psychiatry', '')]),
    ]),
    ('How the Brain Is Built', [
        dict(title='Brain Lateralization', question='What does each half of the brain do, and how divided is the mind when the halves are split?', tag='Neuroscience',
             core=[('Pinto et al. (2017)', 'Split brain: divided perception but undivided consciousness', 'Brain', '', 'Re-tests split-brain patients on what each hemisphere perceives and can report.'),
                   ('Güntürkün et al. (2020)', 'Brain lateralization: a comparative perspective', 'Physiological Reviews', '', 'Reviews brain asymmetry across vertebrates: its origins, development and benefits.')],
             opt=[('Vingerhoets et al. (2019)', 'Phenotypes in hemispheric functional segregation? Perspectives and challenges', 'Physics of Life Reviews', ''),
                  ('Broca (1865)', 'Sur le siège de la faculté du langage articulé', "Bulletins de la Société d'Anthropologie de Paris", ''),
                  ('Geschwind (1968)', 'Human brain: left-right asymmetries in temporal speech region', 'Science', '')]),
        dict(title='Network Neuroscience and the Connectome', question='How is the brain wired, and how do signals travel through its networks?', tag='Neuroscience',
             core=[('Glasser et al. (2016)', 'A multi-modal parcellation of human cerebral cortex', 'Nature', '', 'Maps human cortical areas by combining structure, function, connectivity and topography.'),
                   ('Seguin et al. (2023)', 'Brain network communication: concepts, models and applications', 'Nature Reviews Neuroscience', '', 'Compares routing and diffusion models of how signals travel through brain networks.')],
             opt=[('Yeo et al. (2011)', 'The organization of the human cerebral cortex estimated by intrinsic functional connectivity', 'Journal of Neurophysiology', ''),
                  ('Sporns et al. (2005)', 'The human connectome: a structural description of the human brain', 'PLoS Computational Biology', ''),
                  ('Bullmore & Sporns (2009)', 'Complex brain networks: graph theoretical analysis of structural and functional systems', 'Nature Reviews Neuroscience', '')]),
        dict(title='Brains as Dynamical Systems', question='How does brain activity unfold over time, and can we recover the rules behind it?', tag='Neuroscience',
             core=[('Breakspear (2017)', 'Dynamic models of large-scale brain activity', 'Nature Neuroscience', '', 'Reviews how neural mass and field models account for resting activity, multistability and seizures.'),
                   ('Durstewitz et al. (2023)', 'Reconstructing computational system dynamics from neural data with recurrent neural networks', 'Nature Reviews Neuroscience', '', 'Shows how recurrent neural networks can recover a system’s dynamics from recordings.')],
             opt=[('Deco et al. (2011)', 'Emerging concepts for the dynamical organization of resting-state activity in the brain', 'Nature Reviews Neuroscience', ''),
                  ('Cocchi et al. (2017)', 'Criticality in the brain: a synthesis of neurobiology, models and cognition', 'Progress in Neurobiology', ''),
                  ('Sanz Leon et al. (2013)', 'The Virtual Brain: a simulator of primate brain network dynamics', 'Frontiers in Neuroinformatics', '')]),
    ]),
    ('The Predicting Brain', [
        dict(title='The Brain as a Prediction Machine', question='Does the brain mainly predict the world rather than react to it?', tag='Neuroscience',
             core=[('Rao & Ballard (1999)', 'Predictive coding in the visual cortex: a functional interpretation of some extra-classical receptive-field effects', 'Nature Neuroscience', '', 'A model of visual cortex in which feedback connections carry predictions.'),
                   ('Friston (2010)', 'The free-energy principle: a unified brain theory?', 'Nature Reviews Neuroscience', '', 'Proposes a single principle, free-energy minimisation, for perception, action and learning.')],
             opt=[('Clark (2013)', 'Whatever next? Predictive brains, situated agents, and the future of cognitive science', 'Behavioral and Brain Sciences', ''),
                  ('Millidge et al. (2022)', 'Predictive coding: a theoretical and experimental review', 'arXiv', 'https://arxiv.org/abs/2107.12979'),
                  ('Adams et al. (2013)', 'The computational anatomy of psychosis', 'Frontiers in Psychiatry', '')]),
        dict(title='Dopamine and Reward Prediction Error', question='What does dopamine signal, and how does the brain learn from surprise?', tag='Neuroscience',
             core=[('Schultz et al. (1997)', 'A neural substrate of prediction and reward', 'Science', '', 'Relates the firing of midbrain dopamine neurons to a learning signal from reinforcement learning.'),
                   ('Montague et al. (1996)', 'A framework for mesencephalic dopamine systems based on predictive Hebbian learning', 'Journal of Neuroscience', '', 'Proposes how midbrain dopamine neurons could implement temporal-difference learning.')],
             opt=[('Berridge & Robinson (1998)', 'What is the role of dopamine in reward: hedonic impact, reward learning, or incentive salience?', 'Brain Research Reviews', ''),
                  ('Steinberg et al. (2013)', 'A causal link between prediction errors, dopamine neurons and learning', 'Nature Neuroscience', ''),
                  ('Dabney et al. (2020)', 'A distributional code for value in dopamine-based reinforcement learning', 'Nature', '')]),
    ]),
    ('From Many Brains to One', [
        dict(title='Big Data and Population Neuroscience', question='How many people does a reliable brain study need?', tag='Neuroscience',
             core=[('Button et al. (2013)', 'Power failure: why small sample size undermines the reliability of neuroscience', 'Nature Reviews Neuroscience', '', 'Estimates statistical power across neuroscience and what low power does to findings.'),
                   ('Marek et al. (2022)', 'Reproducible brain-wide association studies require thousands of individuals', 'Nature', '', 'Tests how many participants brain-wide association studies need to be reproducible.')],
             opt=[('Ioannidis (2005)', 'Why most published research findings are false', 'PLoS Medicine', ''),
                  ('Miller et al. (2016)', 'Multimodal population brain imaging in the UK Biobank prospective epidemiological study', 'Nature Neuroscience', ''),
                  ('Paus (2010)', 'Population neuroscience: why and how', 'Human Brain Mapping', '')]),
        dict(title='Normative Modelling and Brain Charts', question='Can we chart each brain against a healthy reference, the way paediatricians chart growth?', tag='Neuroscience',
             core=[('Marquand et al. (2016)', 'Understanding heterogeneity in clinical cohorts using normative models: beyond case-control studies', 'Biological Psychiatry', '', 'Introduces normative modelling as an alternative to case–control comparisons.'),
                   ('Bethlehem et al. (2022)', 'Brain charts for the human lifespan', 'Nature', '', 'Builds reference charts of brain structure across the lifespan from over 100,000 scans.')],
             opt=[('Wolfers et al. (2018)', 'Mapping the heterogeneous phenotype of schizophrenia and bipolar disorder using normative models', 'JAMA Psychiatry', ''),
                  ('Rutherford et al. (2022)', 'Charting brain growth and aging at high spatial precision', 'eLife', ''),
                  ('Sharma et al. (2026)', "Transferable conditional brain charts link cortico-subcortical structure to Alzheimer's disease progression", 'arXiv', '')]),
    ]),
    ('Machines That Learn', [
        dict(title='Deep Learning', question='Why did deep networks suddenly work, and what do they learn?', tag='Machine learning',
             core=[('Krizhevsky et al. (2012)', 'ImageNet classification with deep convolutional neural networks', 'NeurIPS', '', 'AlexNet: the deep convolutional network that changed image recognition.'),
                   ('LeCun et al. (2015)', 'Deep learning', 'Nature', '', 'Three of its pioneers explain representation learning with backpropagation and where it is heading.')],
             opt=[('Rumelhart et al. (1986)', 'Learning representations by back-propagating errors', 'Nature', ''),
                  ('Yamins & DiCarlo (2016)', 'Using goal-driven deep learning models to understand sensory cortex', 'Nature Neuroscience', ''),
                  ('He et al. (2016)', 'Deep residual learning for image recognition', 'CVPR', '')]),
        dict(title='Reinforcement Learning', question='How can an agent learn from rewards alone, and what does this share with the brain?', tag='Machine learning',
             core=[('Silver et al. (2017)', 'Mastering the game of Go without human knowledge', 'Nature', 'https://doi.org/10.1038/nature24270', 'AlphaGo Zero: an agent that learns Go by playing against itself, without human games.'),
                   ('Mnih et al. (2015)', 'Human-level control through deep reinforcement learning', 'Nature', '', 'One deep reinforcement learning agent learns many Atari games from pixels and score.')],
             opt=[('Sutton (1988)', 'Learning to predict by the methods of temporal differences', 'Machine Learning', ''),
                  ('Botvinick et al. (2020)', 'Deep reinforcement learning and its neuroscientific implications', 'Neuron', 'https://arxiv.org/abs/2007.03750'),
                  ('Ouyang et al. (2022)', 'Training language models to follow instructions with human feedback', 'NeurIPS', 'https://arxiv.org/abs/2203.02155')]),
        dict(title='Large Language Models, Scaling and Psychiatry', question='What makes language models so capable, and how should they be used in mental health care?', tag='Machine learning',
             core=[('Vaswani et al. (2017)', 'Attention is all you need', 'NeurIPS', 'https://arxiv.org/abs/1706.03762', 'Introduces the Transformer, the architecture behind today’s language models.'),
                   ('Stade et al. (2024)', 'Large language models could change the future of behavioral healthcare: a proposal for responsible development and evaluation', 'npj Mental Health Research', '', 'Proposes how language models should be developed and evaluated for mental-health care.')],
             opt=[('Kaplan et al. (2020)', 'Scaling laws for neural language models', 'arXiv', 'https://arxiv.org/abs/2001.08361'),
                  ('Schrimpf et al. (2021)', 'The neural architecture of language: integrative modeling converges on predictive processing', 'PNAS', ''),
                  ('Kosinski (2024)', 'Evaluating large language models in theory of mind tasks', 'PNAS', '')]),
    ]),
    ('What It Is Like', [
        dict(title='Theories of Consciousness', question='What would a theory of consciousness have to explain, and how can it be tested?', tag='Neuroscience',
             core=[('Chalmers (1995)', 'Facing up to the problem of consciousness', 'Journal of Consciousness Studies', '', 'Separates the “easy” problems of consciousness from the hard problem of experience.'),
                   ('Dehaene et al. (2011)', 'Experimental and theoretical approaches to conscious processing', 'Neuron', '', 'Reviews experiments on conscious access and the global neuronal workspace theory.')],
             opt=[('Tononi (2008)', 'Consciousness as integrated information: a provisional manifesto', 'Biological Bulletin', ''),
                  ('Seth (2015)', 'The cybernetic Bayesian brain: from interoceptive inference to sensorimotor contingencies', 'Open MIND', ''),
                  ('Cogitate Consortium (2025)', 'Adversarial testing of global neuronal workspace and integrated information theories of consciousness', 'Nature', '')]),
        dict(title='Meditation and Introspection', question='What does meditation train, and can we trust what people report about their own minds?', tag='Psychology',
             core=[('Tang et al. (2015)', 'The neuroscience of mindfulness meditation', 'Nature Reviews Neuroscience', '', 'Frames meditation as training of attention, emotion regulation and self-awareness, and reviews the brain evidence.'),
                   ('Hoge et al. (2023)', 'Mindfulness-based stress reduction vs escitalopram for the treatment of adults with anxiety disorders', 'JAMA Psychiatry', '', 'A randomised trial comparing mindfulness training with an antidepressant for anxiety disorders.')],
             opt=[('Nisbett & Wilson (1977)', 'Telling more than we can know: verbal reports on mental processes', 'Psychological Review', 'https://hdl.handle.net/2027.42/92167'),
                  ('Fox et al. (2012)', 'Meditation experience predicts introspective accuracy', 'PLoS ONE', 'https://doi.org/10.1371/journal.pone.0045370'),
                  ('Dahl et al. (2015)', 'Reconstructing and deconstructing the self: cognitive mechanisms in meditation practice', 'Trends in Cognitive Sciences', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4595910/')]),
    ]),
]
