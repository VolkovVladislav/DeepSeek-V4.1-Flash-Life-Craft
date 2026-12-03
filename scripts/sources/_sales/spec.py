# -*- coding: utf-8 -*-
"""Спецификация курса «Покупатель уже решил» — 18 глав (16 в неделях + intro + final)."""

COURSE_TITLE = "Покупатель уже решил"
SLUG = "sales-psychology"

DESCRIPTION = (
    "Курс о том, как на самом деле принимается решение о покупке. Мы разберём, почему эмоция "
    "выбирает, а разум только объясняет выбор, как читать сигналы готовности и признаки сомнения, "
    "что делают с ценой якоря, дефицит и социальное доказательство. Отдельная часть — механики "
    "влияния и граница между убеждением и манипуляцией."
)

AUDIENCE = [
    "Продавцы и менеджеры, которые хотят понимать клиента, а не давить",
    "Предприниматели, которые продают свой продукт лично",
    "Покупатели, уставшие от того, что ими управляют",
    "Все, кто ведёт переговоры о цене, сроках и условиях",
]

OUTCOMES = [
    "Понимать, как эмоция и рациональность делят между собой работу при выборе",
    "Замечать сигналы готовности купить и признаки сомнения",
    "Объяснять, почему цена воспринимается выше или ниже, чем есть",
    "Распознавать механики влияния и отличать их от манипуляции",
    "Разбирать возражение до его настоящей причины, а не до заявленной",
]

FURTHER = [
    "Чалдини, Р. «Психология влияния» — о механизмах, которые работают без давления.",
    "Канеман, Д. «Думай медленно, решай быстро» — о двух системах мышления.",
    "Ариели, Д. «Предсказуемо иррациональный» — о странностях потребительского выбора.",
    "Шварц, Б. «Парадокс выбора» — о том, почему обилие вариантов мешает решать.",
    "Рэкхем, Н. «СПИН-продажи» — о вопросах, которые ведут покупателя к решению.",
    "Диксон, М., Адамсон, Б. «Продавец-претендент» — о разговоре, который меняет взгляд.",
]

SOURCES = [
    "Kahneman, D. Thinking, Fast and Slow. Farrar, Straus and Giroux, 2011.",
    "Kahneman, D., Tversky, A. Prospect Theory: An Analysis of Decision under Risk. Econometrica, 1979.",
    "Tversky, A., Kahneman, D. Judgment under Uncertainty: Heuristics and Biases. Science, 1974.",
    "Tversky, A., Kahneman, D. Loss Aversion in Riskless Choice: A Reference-Dependent Model. Quarterly Journal of Economics, 1991.",
    "Tversky, A., Kahneman, D. The Framing of Decisions and the Psychology of Choice. Science, 1981.",
    "Kahneman, D., Knetsch, J. L., Thaler, R. H. Anomalies: The Endowment Effect, Loss Aversion, and Status Quo Bias. Journal of Economic Perspectives, 1991.",
    "Knetsch, J. L. The Endowment Effect and Evidence of Nonreversible Indifference Curves. American Economic Review, 1989.",
    "Thaler, R. H. Mental Accounting and Consumer Choice. Marketing Science, 1985.",
    "Thaler, R. H. Toward a Positive Theory of Consumer Choice. Journal of Economic Behavior and Organization, 1980.",
    "Thaler, R. H. Misbehaving: The Making of Behavioral Economics. W. W. Norton, 2015.",
    "Cialdini, R. B. Influence: The Psychology of Persuasion. HarperBusiness, 1984.",
    "Cialdini, R. B. Pre-Suasion: A Revolutionary Way to Influence and Persuade. Simon & Schuster, 2016.",
    "Cialdini, R. B., Goldstein, N. J. Social Influence: Compliance and Conformity. Annual Review of Psychology, 2004.",
    "Cialdini, R. B., Reno, R. R., Kallgren, C. A. A Focus Theory of Normative Conduct. Journal of Personality and Social Psychology, 1990.",
    "Goldstein, N. J., Cialdini, R. B., Griskevicius, V. A Room with a Viewpoint: Using Social Norms to Motivate Environmental Conservation in Hotels. Journal of Consumer Research, 2008.",
    "Cialdini, R. B., Vincent, J. E., Lewis, S. K., Catalan, J., Wheeler, D., Darby, B. L. Reciprocal Concessions Procedure for Inducing Compliance: The Door-in-the-Face Technique. Journal of Personality and Social Psychology, 1975.",
    "Freedman, J. L., Fraser, S. C. Compliance without Pressure: The Foot-in-the-Door Technique. Journal of Personality and Social Psychology, 1966.",
    "Gouldner, A. W. The Norm of Reciprocity: A Preliminary Statement. American Sociological Review, 1960.",
    "Regan, D. T. Effects of a Favor and Liking on Compliance. Journal of Experimental Social Psychology, 1971.",
    "Festinger, L. A Theory of Cognitive Dissonance. Stanford University Press, 1957.",
    "Festinger, L., Carlsmith, J. M. Cognitive Consequences of Forced Compliance. Journal of Abnormal and Social Psychology, 1959.",
    "Milgram, S. Obedience to Authority. Harper & Row, 1974.",
    "Asch, S. E. Studies of Independence and Conformity. Psychological Monographs, 1956.",
    "Sherif, M. The Psychology of Social Norms. Harper, 1936.",
    "Deutsch, M., Gerard, H. B. A Study of Normative and Informational Social Influences upon Individual Judgment. Journal of Abnormal and Social Psychology, 1955.",
    "Latané, B., Wolf, S. The Social Impact of Majorities and Minorities. Psychological Review, 1981.",
    "Petty, R. E., Cacioppo, J. T. The Elaboration Likelihood Model of Persuasion. Advances in Experimental Social Psychology, 1986.",
    "Petty, R. E., Cacioppo, J. T. Communication and Persuasion: Central and Peripheral Routes to Attitude Change. Springer, 1986.",
    "Chaiken, S. Heuristic Versus Systematic Information Processing and the Use of Source Versus Message Cues in Persuasion. Journal of Personality and Social Psychology, 1980.",
    "Eagly, A. H., Chaiken, S. The Psychology of Attitudes. Harcourt Brace, 1993.",
    "Zajonc, R. B. Attitudinal Effects of Mere Exposure. Journal of Personality and Social Psychology, 1968.",
    "Damasio, A. R. Descartes' Error: Emotion, Reason, and the Human Brain. Putnam, 1994.",
    "Bechara, A., Damasio, H., Tranel, D., Damasio, A. R. Deciding Advantageously Before Knowing the Advantageous Strategy. Science, 1997.",
    "Loewenstein, G. F., Weber, E. U., Hsee, C. K., Welch, N. Risk as Feelings. Psychological Bulletin, 2001.",
    "Schwarz, N. Feelings as Information: Informational and Motivational Functions of Affective States. Handbook of Motivation and Cognition, 1990.",
    "Pham, M. T. Emotion and Rationality: A Critical Review and Interpretation of Empirical Evidence. Review of General Psychology, 2007.",
    "Shiv, B., Fedorikhin, A. Heart and Mind in Conflict: The Interplay of Affect and Cognition in Consumer Decision Making. Journal of Consumer Research, 1999.",
    "Worchel, S., Lee, J., Adewole, A. Effects of Supply and Demand on Ratings of Object Value. Journal of Personality and Social Psychology, 1975.",
    "Lynn, M. Scarcity Effects on Value: A Quantitative Review of the Commodity Theory Literature. Psychology and Marketing, 1991.",
    "Lynn, M. The Psychology of Unavailability: Explaining Scarcity and Cost Effects on Value. Basic and Applied Social Psychology, 1992.",
    "Brehm, J. W. A Theory of Psychological Reactance. Academic Press, 1966.",
    "Brehm, S. S., Brehm, J. W. Psychological Reactance: A Theory of Freedom and Control. Academic Press, 1981.",
    "Kunda, Z. The Case for Motivated Reasoning. Psychological Bulletin, 1990.",
    "Ditto, P. H., Lopez, D. F. Motivated Skepticism: Use of Differential Decision Criteria for Preferred and Nonpreferred Conclusions. Journal of Personality and Social Psychology, 1992.",
    "Kruglanski, A. W., Webster, D. M., Klem, A. Motivated Resistance and Openness to Persuasion in the Presence or Absence of Prior Knowledge. Journal of Personality and Social Psychology, 1993.",
    "Mussweiler, T., Strack, F. Numeric Judgments under Uncertainty: The Role of Knowledge in Anchoring. Journal of Experimental Social Psychology, 2000.",
    "Mussweiler, T., Englich, B. Subliminal Anchoring: Anchors in Judgments of Substance and Source. Social Cognition, 2005.",
    "Northcraft, G. B., Neale, M. A. Experts, Amateurs, and Real Estate: An Anchoring-and-Adjustment Perspective on Property Pricing Decisions. Organizational Behavior and Human Decision Processes, 1987.",
    "Englich, B., Mussweiler, T., Strack, F. Playing Dice with Criminal Sentences: The Influence of Irrelevant Anchors on Experts' Judicial Decision Making. Personality and Social Psychology Bulletin, 2006.",
    "Ariely, D., Loewenstein, G., Prelec, D. Coherent Arbitrariness: Stable Demand Curves without Stable Preferences. Quarterly Journal of Economics, 2003.",
    "Ariely, D. Predictably Irrational: The Hidden Forces That Shape Our Decisions. HarperCollins, 2008.",
    "Simonson, I., Tversky, A. Choice in Context: Tradeoff Contrast and Extremeness Aversion. Journal of Marketing Research, 1992.",
    "Tversky, A., Simonson, I. Context-Dependent Preferences. Management Science, 1993.",
    "Huber, J., Payne, J. W., Puto, C. Adding Asymmetrically Dominated Alternatives: Violations of Regularity and the Similarity Hypothesis. Journal of Consumer Research, 1982.",
    "Hsee, C. K. Less Is Better: When Low-Value Options Are Valued More Highly than High-Value Options. Journal of Behavioral Decision Making, 1998.",
    "Iyengar, S. S., Lepper, M. R. When Choice is Demotivating: Can One Desire Too Much of a Good Thing? Journal of Personality and Social Psychology, 2000.",
    "Schwartz, B. The Paradox of Choice: Why More Is Less. Harper Perennial, 2004.",
    "Schwartz, B., Ward, A., Monterosso, J., Lyubomirsky, S., White, K., Lehman, D. R. Maximizing Versus Satisficing: Happiness Is a Matter of Choice. Journal of Personality and Social Psychology, 2002.",
    "Simon, H. A. A Behavioral Model of Rational Choice. Quarterly Journal of Economics, 1955.",
    "Bettman, J. R., Luce, M. F., Payne, J. W. Constructive Consumer Choice Processes. Journal of Consumer Research, 1998.",
    "Payne, J. W., Bettman, J. R., Johnson, E. J. The Adaptive Decision Maker. Cambridge University Press, 1993.",
    "Rao, A. R., Monroe, K. B. The Effect of Price, Brand Name, and Store Name on Buyers' Perceptions of Product Quality: An Integrative Review. Journal of Marketing Research, 1989.",
    "Monroe, K. B. Pricing: Making Profitable Decisions. McGraw-Hill, 1990.",
    "Zeithaml, V. A. Consumer Perceptions of Price, Quality, and Value: A Means-End Model and Synthesis of Evidence. Journal of Marketing, 1988.",
    "Grewal, D., Monroe, K. B., Krishnan, R. The Effects of Price-Comparison Advertising on Buyers' Perceptions of Acquisition Value, Transaction Value, and Behavioral Intentions. Journal of Marketing, 1998.",
    "Rackham, N. SPIN Selling. McGraw-Hill, 1988.",
    "Rackham, N., DeVincentis, J. Rethinking the Sales Force: Redefining Selling to Create and Capture Customer Value. McGraw-Hill, 1999.",
    "Dixon, M., Adamson, B. The Challenger Sale: Taking Control of the Customer Conversation. Portfolio, 2011.",
    "Adamson, B., Dixon, M., Toman, N. The Challenger Customer. Portfolio, 2015.",
    "Miller, R. B., Heiman, S. E. Strategic Selling. William Morrow, 1985.",
    "Anderson, J. C., Narus, J. A. Business Marketing: Understand What Customers Value. Harvard Business Review, 1998.",
    "Anderson, J. C., Narus, J. A., van Rossum, W. Customer Value Propositions in Business Markets. Harvard Business Review, 2006.",
    "Oliver, R. L. Satisfaction: A Behavioral Perspective on the Consumer. McGraw-Hill, 1997.",
    "Oliver, R. L., Swan, J. E. Consumer Perceptions of Interpersonal Equity and Satisfaction in Transactions: A Field Survey Approach. Journal of Marketing, 1989.",
    "Folkes, V. S. Consumer Reactions to Product Failure: An Attributional Approach. Journal of Consumer Research, 1984.",
    "Weiner, B. An Attributional Theory of Motivation and Emotion. Springer, 1986.",
    "Bitner, M. J. Evaluating Service Encounters: The Effects of Physical Surroundings and Employee Responses. Journal of Marketing, 1990.",
    "Bitner, M. J. Servicescapes: The Impact of Physical Surroundings on Customers and Employees. Journal of Marketing, 1992.",
]

WEEKS = [
    (
        "Неделя 1. Как принимается решение о покупке",
        "Разбираем, что происходит в голове покупателя до того, как он произносит «беру». "
        "Учимся замечать сигналы готовности и признаки сомнения — и не путать одно с другим.",
        [
            ("Модуль 1. Два процесса, а не один",
             "Смотрим, как эмоциональная оценка опережает рациональное объяснение и что из этого следует для разговора.",
             ["decision-before-words", "emotion-chooses-reason-justifies"]),
            ("Модуль 2. Что говорит покупатель",
             "Учимся читать вопросы, паузы и оговорки как информацию о стадии решения.",
             ["signals-of-readiness", "signals-of-doubt"]),
        ],
    ),
    (
        "Неделя 2. Рамки, в которых живёт цена",
        "Разбираем, почему одна и та же сумма воспринимается по-разному. Цена как число, "
        "цена как сравнение и цена как история, которую рассказывает продавец.",
        [
            ("Модуль 1. Восприятие цены",
             "Изучаем, из чего складывается ощущение «дорого» и «нормально» и как на него влияет контекст.",
             ["price-is-not-a-number", "anchoring"]),
            ("Модуль 2. Дефицит и примеры других",
             "Разбираем два самых сильных ускорителя решения и их этические границы.",
             ["scarcity-and-urgency", "social-proof"]),
        ],
    ),
    (
        "Неделя 3. Механики влияния",
        "Разбираем четыре механизма, которые работают почти автоматически: авторитет, "
        "обязательство, взаимность и владение. Смотрим, как они устроены и где превращаются в манипуляцию.",
        [
            ("Модуль 1. Авторитет и обязательство",
             "Понимаем, почему знаки статуса и маленькие «да» меняют решение сильнее, чем аргументы.",
             ["authority", "commitment-and-consistency"]),
            ("Модуль 2. Взаимность и владение",
             "Разбираем, как долг и чувство «это уже моё» смещают оценку в пользу покупки.",
             ["reciprocity", "ownership-effect"]),
        ],
    ),
    (
        "Неделя 4. Разговор, возражения и границы",
        "Переходим к практике: как устроен выбор, откуда берутся возражения, зачем в продажах "
        "молчание и где проходит граница между убеждением и обманом.",
        [
            ("Модуль 1. Выбор и возражения",
             "Разбираем, почему большой выбор мешает, и как докопаться до настоящей причины возражения.",
             ["choice-paralysis", "real-objections"]),
            ("Модуль 2. Тишина и этика",
             "Изучаем паузу как инструмент и собираем критерии честного убеждения.",
             ["silence-in-sales", "ethics-of-persuasion"]),
        ],
    ),
]
