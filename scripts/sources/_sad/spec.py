# -*- coding: utf-8 -*-
"""Спецификация курса «Улыбка, за которой грусть» — 18 глав (16 в неделях + intro + final)."""

COURSE_TITLE = "Улыбка, за которой грусть"
SLUG = "sadness-hidden"

DESCRIPTION = (
    "Курс о том, как замечать, что близкому человеку плохо, даже если он улыбается. Мы разберём, "
    "почему люди скрывают грусть, какие изменения в поведении, речи, сне и аппетите стоит замечать "
    "и как отличить обычную печаль от состояния, в котором нужна помощь специалиста. Отдельная "
    "часть — как спрашивать, чего не говорить и как позаботиться о себе."
)

AUDIENCE = [
    "Тем, кто чувствует, что близкий человек закрылся, но не знает, как подойти",
    "Родителям и партнёрам, которые хотят замечать плохое раньше, а не позже",
    "Руководителям, у которых в команде есть люди под нагрузкой",
    "Всем, кто сам носит улыбку поверх усталости",
]

OUTCOMES = [
    "Понимать, почему люди скрывают плохое состояние, и замечать, как это выглядит",
    "Замечать изменения в поведении, речи, сне и аппетите",
    "Отличать обычную печаль от состояния, требующего помощи",
    "Знать, как спрашивать прямо и что не стоит говорить",
    "Понимать, когда нужен специалист и как поддержать до его появления",
]

FURTHER = [
    "Стайрон, У. «Зримая тьма» — о переживании депрессии изнутри.",
    "Соломон, Э. «Полуденный демон» — об истории изучения депрессии.",
    "Готтлиб, Л. «Другая сторона печали» — о том, как переживают тяжёлое состояние близкие.",
    "Гоулман, Д. «Эмоциональный интеллект» — о регуляции эмоций и её пределах.",
    "Браун, Б. «Все из-за меня» — о стыде и его роли в молчании.",
    "Ялом, И. «Экзистенциальная психотерапия» — о смысле и его потере.",
]

SOURCES = [
    "Freud, S. Mourning and Melancholia. The Standard Edition of the Complete Psychological Works of Sigmund Freud, 1917.",
    "Beck, A. T. Cognitive Therapy and the Emotional Disorders. International Universities Press, 1976.",
    "Beck, A. T., Rush, A. J., Shaw, B. F., Emery, G. Cognitive Therapy of Depression. Guilford Press, 1979.",
    "Kovacs, M., Beck, A. T. Maladaptive Cognitive Structures in Depression. American Journal of Psychiatry, 1978.",
    "Brown, G. W., Harris, T. Social Origins of Depression: A Study of Psychiatric Disorder in Women. Tavistock, 1978.",
    "Brown, G. W., Harris, T. O. Depression. Handbook of Life Stress, Cognition and Health, 1989.",
    "Gotlib, I. H., Hammen, C. L. Handbook of Depression. Guilford Press, 2009.",
    "Kendler, K. S., Gardner, C. O., Prescott, C. A. Toward a Comprehensive Developmental Model for Major Depression in Women. American Journal of Psychiatry, 2002.",
    "Kessler, R. C., Berglund, P., Demler, O., Jin, R., Merikangas, K. R., Walters, E. E. Lifetime Prevalence and Age-of-Onset Distributions of DSM-IV Disorders. Archives of General Psychiatry, 2005.",
    "Kessler, R. C., Bromet, E. J. The Epidemiology of Depression Across Cultures. Annual Review of Public Health, 2013.",
    "Lewinsohn, P. M., Joiner, T. E., Rohde, P. Evaluation of Cognitive Diathesis-Stress Models for Depression. Journal of Abnormal Psychology, 2001.",
    "Joiner, T. E. Why People Die by Suicide. Harvard University Press, 2005.",
    "Joiner, T. E., Van Orden, K. A., Witte, T. K., Rudd, M. D. The Interpersonal Theory of Suicide. Psychological Review, 2009.",
    "Klonsky, E. D., May, A. M. The Three-Step Theory (3ST): A New Theory of Suicide Rooted in the Idea of Pain and Hopelessness. International Journal of Cognitive Therapy, 2015.",
    "Klonsky, E. D., Saffer, B. Y., Bryan, C. J. Ideation-to-Action Theories of Suicide: A Conceptual and Empirical Update. Current Opinion in Psychology, 2018.",
    "Mann, J. J., Apter, A., Bertolote, J., et al. Suicide Prevention Strategies: A Systematic Review. JAMA, 2005.",
    "Stanley, B., Brown, G. K. Safety Planning Intervention: A Brief Intervention to Mitigate Suicide Risk. Cognitive and Behavioral Practice, 2012.",
    "Stanley, B., Brown, G. K., Brenner, L. A. Comparison of the Safety Planning Intervention With Follow-up vs Usual Care of Suicidal Patients. JAMA Psychiatry, 2018.",
    "D'Zurilla, T. J., Nezu, A. M. Problem-Solving Therapy: A Social Competence Approach to Clinical Intervention. Springer, 2007.",
    "Nezu, A. M., Nezu, C. M., D'Zurilla, T. J. Solving Life's Problems: A 5-Step Guide to Enhanced Well-Being. Springer, 2007.",
    "Cuijpers, P., Sijbrandij, M., Koole, S. L., Andersson, G., Beekman, A. T., Reynolds, C. F. The Efficacy of Psychotherapy and Pharmacotherapy for Anxiety and Depression. World Psychiatry, 2014.",
    "Cuijpers, P., Karyotaki, E., Weitz, E., et al. The Effects of Psychotherapies for Major Depression in Adults on Remission. Journal of Affective Disorders, 2014.",
    "Jacobson, N. S., Dobson, K. S., Truax, P. A., et al. A Component Analysis of Cognitive-Behavioral Treatment for Depression. Journal of Consulting and Clinical Psychology, 1996.",
    "Hollon, S. D., DeRubeis, R. J., Shelton, R. C., et al. Prevention of Relapse Following Cognitive Therapy vs Medications in Moderate to Severe Depression. Archives of General Psychiatry, 2005.",
    "Rush, A. J., Trivedi, M. H., Wisniewski, S. R., et al. Acute and Longer-Term Outcomes in Depressed Outpatients Requiring One or Several Treatment Steps. American Journal of Psychiatry, 2006.",
    "Gelenberg, A. J., Freeman, M. P., Markowitz, J. C., et al. Practice Guideline for the Treatment of Patients with Major Depressive Disorder. American Psychiatric Association, 2010.",
    "Nolen-Hoeksema, S. Responses to Depression and Their Effects on the Duration of Depressive Episodes. Journal of Abnormal Psychology, 1991.",
    "Nolen-Hoeksema, S., Wisco, B. E., Lyubomirsky, S. Rethinking Rumination. Perspectives on Psychological Science, 2008.",
    "Rude, S. S., Gortner, E. M., Pennebaker, J. W. Language Use of Depressed and Depression-Vulnerable College Students. Cognition and Emotion, 2004.",
    "Pennebaker, J. W., Mayne, T. J., Francis, M. E. Linguistic Predictors of Adaptive Bereavement. Journal of Personality and Social Psychology, 1997.",
    "Pennebaker, J. W., Chung, C. K., Ireland, M., Gonzales, A., Booth, R. J. The Development and Psychometric Properties of LIWC2007. LIWC.net, 2007.",
    "Stirman, S. W., Pennebaker, J. W. Word Use in the Poetry of Suicidal and Nonsuicidal Poets. Psychosomatic Medicine, 2001.",
    "Tausczik, Y. R., Pennebaker, J. W. The Psychological Meaning of Words: LIWC and Computerized Text Analysis Methods. Journal of Language and Social Psychology, 2010.",
    "Ekman, P., Friesen, W. V. Nonverbal Leakage and Clues to Deception. Psychiatry, 1969.",
    "Ekman, P. Telling Lies: Clues to Deceit in the Marketplace, Politics, and Marriage. W. W. Norton & Company, 2001.",
    "Ekman, P., Friesen, W. V., O'Sullivan, M. Smiles When Lying. Journal of Personality and Social Psychology, 1988.",
    "Frank, M. G., Ekman, P., Friesen, W. V. Behavioral Markers and Recognizability of the Smile of Enjoyment. Journal of Personality and Social Psychology, 1993.",
    "Scherer, K. R. Vocal Communication of Emotion: A Review of Research Paradigms. Speech Communication, 2003.",
    "Gross, J. J. The Emerging Field of Emotion Regulation: An Integrative Review. Review of General Psychology, 1998.",
    "Gross, J. J., John, O. P. Individual Differences in Two Emotion Regulation Processes. Journal of Personality and Social Psychology, 2003.",
    "Gross, J. J. Emotion Regulation: Current Status and Future Prospects. Psychological Inquiry, 2015.",
    "Hochschild, A. R. The Managed Heart: Commercialization of Human Feeling. University of California Press, 1983.",
    "Grandey, A. A. Emotion Regulation in the Workplace. Journal of Occupational Health Psychology, 2000.",
    "Goffman, E. The Presentation of Self in Everyday Life. Doubleday, 1959.",
    "Goffman, E. Stigma: Notes on the Management of Spoiled Identity. Prentice-Hall, 1963.",
    "Corrigan, P. W., Watson, A. C. Understanding the Impact of Stigma on People with Mental Illness. World Psychiatry, 2002.",
    "Corrigan, P. W. How Stigma Interferes with Mental Health Care. American Psychologist, 2004.",
    "Link, B. G., Phelan, J. C. Conceptualizing Stigma. Annual Review of Sociology, 2001.",
    "Vogel, D. L., Wade, N. G., Haake, S. Measuring the Self-Stigma Associated with Seeking Psychological Help. Journal of Counseling Psychology, 2006.",
    "Clement, S., Schauman, O., Graham, T., et al. What Is the Impact of Mental Health-Related Stigma on Help-Seeking? A Systematic Review of Quantitative and Qualitative Studies. Psychological Medicine, 2015.",
    "Schnyder, N., Panczak, R., Groth, N., Schultze-Lutter, F. Association Between Mental Health-Related Stigma and Active Help-Seeking. British Journal of Psychiatry, 2017.",
    "Bowlby, J. Attachment and Loss: Volume 1. Attachment. Basic Books, 1969.",
    "Bowlby, J. Attachment and Loss: Volume 2. Separation: Anxiety and Anger. Basic Books, 1973.",
    "Ainsworth, M. D. S., Blehar, M. C., Waters, E., Wall, S. Patterns of Attachment. Erlbaum, 1978.",
    "Mikulincer, M., Shaver, P. R. Attachment in Adulthood: Structure, Dynamics, and Change. Guilford Press, 2007.",
    "Gottman, J. M. Why Marriages Succeed or Fail. Simon & Schuster, 1994.",
    "Gottman, J. M. The Marriage Clinic: A Scientifically Based Marital Therapy. W. W. Norton, 1999.",
    "Gottman, J. M., Levenson, R. W. The Timing of Divorce: Predicting When a Couple Will Divorce From Observed Conflict. Journal of Consulting and Clinical Psychology, 2002.",
    "Rogers, C. R. On Becoming a Person: A Therapist's View of Psychotherapy. Houghton Mifflin, 1961.",
    "Rogers, C. R. Client-Centered Therapy. Houghton Mifflin, 1951.",
    "Miller, W. R., Rollnick, S. Motivational Interviewing: Helping People Change. Guilford Press, 2012.",
    "Miller, W. R., Rose, G. S. Toward a Theory of Motivational Interviewing. American Psychologist, 2009.",
    "Bandura, A. Self-Efficacy: The Exercise of Control. W. H. Freeman, 1997.",
    "Cohen, S., Wills, T. A. Stress, Social Support, and the Buffering Hypothesis. Psychological Bulletin, 1985.",
    "Cohen, S. Social Relationships and Health. American Psychologist, 2004.",
    "Uchino, B. N. Social Support and Health: A Review of Physiological Processes Potentially Underlying Links to Disease Outcomes. Journal of Behavioral Medicine, 2006.",
    "Holt-Lunstad, J., Smith, T. B., Layton, J. B. Social Relationships and Mortality Risk: A Meta-Analytic Review. PLoS Medicine, 2010.",
    "Berkman, L. F., Glass, T., Brissette, I., Seeman, T. E. From Social Integration to Health: Durkheim in the New Millennium. Social Science and Medicine, 2000.",
    "House, J. S., Landis, K. R., Umberson, D. Social Relationships and Health. Science, 1988.",
    "Durkheim, E. Suicide: A Study in Sociology. Free Press, 1897.",
    "Joiner, T. E., Coyne, J. C. The Interactional Nature of Depression: Advances in Interpersonal Approaches. American Psychological Association, 1999.",
    "Coyne, J. C. Depression and the Response of Others. Journal of Abnormal Psychology, 1976.",
    "Hames, J. L., Hagan, C. R., Joiner, T. E. Interpersonal Processes in Depression. Annual Review of Clinical Psychology, 2013.",
    "van Orden, K. A., Witte, T. K., Cukrowicz, K. C., Braithwaite, S. R., Selby, E. A., Joiner, T. E. The Interpersonal Theory of Suicide. Psychological Review, 2010.",
    "Bryan, C. J., Rudd, M. D. Advances in the Assessment of Suicide Risk. Journal of Clinical Psychology, 2006.",
    "Posner, K., Brown, G. K., Stanley, B., et al. The Columbia-Suicide Severity Rating Scale. American Journal of Psychiatry, 2011.",
    "O'Connor, R. C., Kirtley, O. J. The Integrated Motivational-Volitional Model of Suicidal Behaviour. Philosophical Transactions of the Royal Society B, 2018.",
    "Turecki, G., Brent, D. A. Suicide and Suicidal Behaviour. The Lancet, 2016.",
    "Zalsman, G., Hawton, K., Wasserman, D., et al. Suicide Prevention Strategies Revisited: 10-Year Systematic Review. Lancet Psychiatry, 2016.",
]

WEEKS = [
    (
        "Неделя 1. Почему люди скрывают",
        "Разбираем, зачем человек надевает улыбку поверх плохого состояния. "
        "Смотрим, как устроена маска и что она скрывает.",
        [
            ("Модуль 1. Маска",
             "Понимаем, почему скрывать тяжесть считается нормальным и что из этого следует.",
             ["why-people-hide", "social-norms-and-mask"]),
            ("Модуль 2. Что видно сквозь маску",
             "Учимся замечать признаки, которые маска не закрывает.",
             ["hidden-depression-signs", "behavioral-changes"]),
        ],
    ),
    (
        "Неделя 2. Речь, сон и раздражение",
        "Смотрим на три области, где изменения заметны раньше всего: как человек говорит, "
        "как он спит и ест, как реагирует на мелочи.",
        [
            ("Модуль 1. Слова",
             "Разбираем изменения речи и то, о чём человек говорит и о чём молчит.",
             ["speech-changes", "what-is-said-and-unsaid"]),
            ("Модуль 2. Тело и раздражение",
             "Изучаем телесные признаки и раздражительность как частый симптом.",
             ["sleep-and-appetite", "irritability-as-sign"]),
        ],
    ),
    (
        "Неделя 3. Грусть или депрессия",
        "Учимся отличать обычную печаль от состояния, в котором нужна помощь. "
        "Разбираем, как спрашивать и чего не говорить.",
        [
            ("Модуль 1. Различение",
             "Понимаем, почему это различение важно и по каким признакам оно проводится.",
             ["sadness-vs-depression", "how-to-ask"]),
            ("Модуль 2. Разговор",
             "Разбираем, какие слова помогают, а какие закрывают разговор.",
             ["what-not-to-say", "when-to-seek-help"]),
        ],
    ),
    (
        "Неделя 4. Поддержка",
        "Переходим к тому, что можно сделать: как поддержать, как не сгореть самому "
        "и что делать в трудных ситуациях.",
        [
            ("Модуль 1. Формы поддержки",
             "Разбираем, что реально помогает и почему благие намерения иногда вредят.",
             ["forms-of-support", "isolation-and-reconnection"]),
            ("Модуль 2. Забота о себе",
             "Понимаем, как поддерживать, не разрушая себя, и где границы ответственности.",
             ["self-care", "long-run-and-relapse"]),
        ],
    ),
]
