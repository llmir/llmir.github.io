"""Academic CV page shared by the English and Chinese builds."""

from itertools import groupby


def render(zh, profile, scholar, papers, patents, review_venues, venue_metrics, thesis, header, footer, a, e, author_line, author_credit, venue_metric, service_dl, idx):
    L = lambda en, cn: cn if zh else en
    by_id = {paper['id']: paper for paper in papers}

    def work(key, label):
        return a(f'{idx}#{key}', label, 'cv-index-link') + a(by_id[key]['url'], label, 'cv-print-link')

    short_venues = {
        'IEEE Transactions on Medical Imaging': 'IEEE TMI',
        'IEEE Journal of Biomedical and Health Informatics': 'IEEE JBHI',
        'IEEE Transactions on Pattern Analysis and Machine Intelligence': 'IEEE TPAMI',
        'Medical Image Analysis': 'MedIA',
        'Computers in Biology and Medicine': 'CIBM',
        'Knowledge-Based Systems': 'KBS',
        'BenchCouncil FICC 2020': L('FICC 2020, proc.', 'FICC 2020，论文集'),
        'MLMI 2025 at MICCAI': L('MLMI at MICCAI 2025, proc.', 'MICCAI 2025 MLMI，论文集'),
    }

    def publication_venue(paper):
        venue = short_venues.get(paper['venue'], paper.get(L('venue', 'venueZh'), paper['venue']))
        return f'{venue} {paper["year"]}'

    def example(key, label):
        paper = by_id[key]
        details = [publication_venue(paper)]
        if paper['status'] == 'preprint':
            details.append(L('preprint', '预印本'))
        if award := paper.get(L('award', 'awardZh')):
            details.append(award)
        detail = L(', ', '，').join(details)
        return work(key, L(f'{label} ({detail})', f'{label}（{detail}）'))

    def topic(title, body, references=()):
        links = f'<p class="cv-topic-links">{" · ".join(references)}</p>' if references else ''
        return f'<section class="cv-topic"><h4>{e(title)}</h4><p>{e(body)}</p>{links}</section>'

    def role(org, title, dates, body):
        return f'''<article class="cv-entry">
<div class="cv-entry-head"><h3>{org}</h3><span>{e(dates)}</span></div>
<p class="cv-role">{e(title)}</p>{body}</article>'''

    name = L('Li Lin', '林立')
    institution = L('CATL Hong Kong Research Institute (HKRI)', '宁德时代香港研究院（HKRI）')
    position = L('Senior AI Engineer', '高级 AI 工程师')
    university = L('The University of Hong Kong', '香港大学')
    degree = L('PhD in Electrical and Electronic Engineering', '电子与电气工程博士')
    current = role(e(institution), position, L('Nov 2025 – Present', '2025.11 至今'), ''.join((
        topic(
            L('Recursive Self-Improvement (RSI) and Automated Agent Harness Optimization', '递归自我改进（RSI）与 Agent Harness 自动优化'),
            L('I study how execution traces can inform automated harness revisions. I use controlled evaluations across successive revisions to measure cross-task transfer, regression, and whether improvements are sustained across iterations.',
              '研究如何利用执行轨迹自动修订智能体的执行框架，并通过多轮对照评测衡量改进能否持续积累、迁移到新任务，以及能否保留已有能力。')),
        topic(
            L('Multi-Agent AutoResearch Frameworks', '多智能体自主科研框架（Multi-Agent AutoResearch）'),
            L('I develop multi-agent frameworks that coordinate hypothesis development, experimental design, and independent verification for materials research. Applications include machine-learned force fields, materials property prediction, and screening.',
              '开发协同提出假设、设计实验和独立核验结果的多智能体科研框架，应用于机器学习力场、材料性质预测与筛选等方向。')),
        topic(
            L('Multimodal, generalizable AI for battery characterization', '面向电池表征的可泛化多模态 AI'),
            L('I develop advanced signal processing and multimodal AI methods for ultrasonic measurements, scanning electron microscopy (SEM), and other characterization modalities. I study how representations of battery state and microstructure generalize across cells, instruments, and measurement conditions.',
              '针对超声信号、扫描电子显微镜（SEM）图像等互补测量，开发先进信号处理与多模态 AI 方法，研究电池状态与材料微结构表征在不同电芯、仪器及采集条件下的泛化。')),
    )))
    doctoral = role(
        e(university),
        L('Doctoral Researcher, OMEGA Lab · Joint PhD training with SUSTech MedICAL Lab',
          '博士研究人员 · OMEGA Lab · 与南方科技大学 MedICAL Lab 联合培养'),
        L('Sep 2021 – Sep 2025', '2021.09–2025.09'),
        ''.join((
            f'<p class="cv-entry-text">{L("My research in medical imaging and computer vision spans my doctorate and subsequent collaborations.", "我的医学影像与计算机视觉研究从博士阶段延续至后续合作。")}</p>',
            topic(
                L('Data- and annotation-efficient learning', '数据与标注高效学习'),
                L('I develop methods that learn from scarce, incomplete, or noisy supervision and imbalanced data. This work combines anatomy-guided synthesis, prototype-based pseudo-label calibration, and semi-supervised adaptation to make better use of unlabeled scans and underrepresented cases.',
                  '面向标注有限、不完整、含噪及数据分布不均衡等问题，研究解剖先验引导的数据合成、基于原型的伪标签校准与半监督适配，提升模型利用未标注影像和低频病例的能力。'),
                (example('scholar-59', 'TailBoost'), example('scholar-61', L('Annotation-Free TOF-MRA Segmentation', '无标注 TOF-MRA 分割')),
                 example('procns', 'ProCNS'), example('lfsynthseg', 'LF-SynthSeg'), example('scholar-17', 'ASLSeg'), example('yolocurvseg', 'YoloCurvSeg'))),
            topic(
                L('Cross-domain generalization and adaptation', '跨域泛化与自适应'),
                L('I study how imaging models transfer across acquisition domains and annotation protocols. My work includes learned augmentation for unseen domains, complementary teachers for adaptation to multiple unlabeled targets, and anatomy-aware prompting for supervision at different levels of detail.',
                  '研究医学影像模型如何应对采集域和标注规范的变化，包括面向未见域的增强策略学习、面向多个未标注目标域的互补教师适配，以及跨标注粒度的解剖感知提示学习。'),
                (example('unioctsegplus', 'UniOCTSeg++'), example('unioctseg', 'UniOCTSeg'), example('lumos', 'LUMOS'),
                 example('scholar-33', 'RVms'), example('scholar-2', 'AADG'))),
            topic(
                L('Personalized federated learning across data silos', '数据孤岛下的个性化联邦学习'),
                L('I developed personalized federated learning methods for institutions with heterogeneous imaging distributions and weak annotations. Site-aware representation learning, shared and local prompts, and adaptive aggregation or distillation let institutions share knowledge while retaining models suited to their own data.',
                  '面向影像分布与弱标注形式各异的医疗机构，研究个性化联邦学习。通过中心感知表征、共享与本地提示、自适应聚合及蒸馏，在跨机构共享知识的同时保留模型对本地数据的适配能力。'),
                (example('fedlppa', 'FedLPPA'), example('scholar-68', 'pFedWSD'), example('fedicra', 'FedICRA'),
                 a(thesis, L('Doctoral thesis (HKU 2025)', '博士论文（香港大学 2025）')))),
            topic(
                L('Multimodal representation learning and foundation models', '多模态表征学习与基础模型'),
                L('I study transferable representations through masked modeling of 2D and 3D scans, complementary MRI pretraining, and image–report alignment. Related work addresses noisy image–text correspondence and grounds medical vision–language reasoning in clinical knowledge graphs.',
                  '研究二维与三维影像掩码建模、互补 MRI 序列预训练与影像–报告对齐，以学习可跨任务迁移的表征。相关工作进一步处理影像与文本的含噪配对，并利用临床知识图谱支持医学视觉语言推理。'),
                (example('eyegraph', 'EyeGraph'), example('mfmcm', 'MF-MCM'), example('scholar-52', 'MMCM'),
                 example('mirage', 'MIRAGE'), example('uni4eyeplus', 'Uni4Eye++'), example('uni4eye', 'Uni4Eye'), example('prior', 'PRIOR'))),
            topic(
                L('Image synthesis and reconstruction', '影像合成与重建'),
                L('I work on recovering or synthesizing complementary information when acquisitions differ in contrast, resolution, or spatial alignment. Applications include cross-contrast MRI reconstruction, diffusion synthesis for unaligned multiphase CT, and anatomy-guided CT synthesis for PET attenuation correction.',
                  '针对成像对比度、分辨率和空间对齐状态的差异，研究如何恢复或合成互补影像信息，涵盖跨对比度 MRI 重建、配准不完全的多期 CT 扩散合成，以及用于 PET 衰减校正的解剖先验引导 CT 合成。'),
                (example('synlits', 'SynLiTS'), example('scholar-62', 'DAPS'), example('diff4mmlits', 'Diff4MMLiTS'),
                 example('scholar-53', 'SMNet'), example('scholar-27', 'DS³-Net'))),
            topic(
                L('Clinical image analysis and decision support', '临床影像分析与决策支持'),
                L('I contribute to methods that turn imaging evidence into quantitative findings and patient-level assessments. This work spans anatomy-aware measurements, uncertainty-aware PET/CT fusion, 3D OCT diagnosis, and the evaluation of multidisciplinary agents for treatment planning.',
                  '研究如何从影像证据提取定量信息并支持患者级评估，涵盖解剖先验引导的定量分析、考虑不确定性的 PET/CT 融合、三维 OCT 诊断，以及面向治疗方案制定的多学科智能体评测。'),
                (example('focus', 'FOCUS'), example('scholar-57', 'DRAgent'), example('mefn', 'MEFN'),
                 example('scholar-64', L('Non-perfusion Segmentation', '无灌注区分割')), example('scholar-31', 'JOINEDTrans'))),
            topic(
                L('3D computer vision', '三维计算机视觉'),
                L('I also contribute to family-aware models for reconstructing animal pose and shape from single images. This work combines shared representations with family-level supervision to transfer across species.',
                  '参与研究面向动物姿态与形状的单图三维重建，利用动物科级监督组织共享表征，提升跨物种迁移能力。'),
                (example('animerplus', 'AniMer+'), example('animer', 'AniMer'))),
        )),
    )
    early_works = ' · '.join((
        example('bsdanet', 'BSDA-Net'), example('scholar-35', L('Corneal Nerve Segmentation', '角膜神经分割')),
        example('scholar-23', 'EPC-GAN'), example('scholar-25', 'BLU-GAN'),
        example('sustech-sysu', 'SUSTech–SYSU'), example('scholar-11', L('Hemorrhage Detection', '出血病灶检测')),
    ))
    early = role(
        e(L('Southern University of Science and Technology', '南方科技大学')),
        L('Visiting Student and Research Assistant, MedICAL Lab', '访问学生与研究助理 · MedICAL Lab'),
        L('Jul 2019 – Aug 2021', '2019.07–2021.08'),
        f'''<p class="cv-entry-text">{L(
            'I studied lesion detection from coarse annotations, anatomical segmentation, and contrastive image synthesis and enhancement. I was the first-listed author of the SUSTech–SYSU dataset paper in Scientific Data. BSDA-Net first appeared as a preprint during this appointment and was subsequently published at MICCAI 2021.',
            '研究粗标注病灶检测、解剖结构分割，以及基于对比学习的影像合成与增强。以第一作者在 Scientific Data 发表 SUSTech–SYSU 数据集研究。BSDA-Net 于任内发布预印本，后发表于 MICCAI 2021。')}</p>
<p class="cv-topic-links">{early_works}</p>''',
    )
    advisors = a('https://hub.hku.hk/cris/rp/rp00189', L('Kenneth K. Y. Wong', '黄建业')) + L(' and ', '、') + a(
        'https://hub.hku.hk/cris/rp/rp00131', L('Edmund Y. M. Lam', '林彦民'))
    schools = ''.join((
        role(e(university), degree, L('Sep 2021 – Sep 2025', '2021.09–2025.09'),
             f'<p class="cv-entry-text">{L("Advisors","博士导师")} {advisors}</p><p>{a(thesis, L("Towards federated and annotation-efficient deep learning for medical image analysis", "面向医学影像分析的联邦学习与标注高效深度学习"))}</p>'),
        role(e(L('Sun Yat-sen University', '中山大学')),
             L('MS in Information and Communication Engineering', '信息与通信工程硕士'),
             L('Sep 2018 – Jun 2021', '2018.09–2021.06'),
             f'<p class="cv-entry-text">{L("Outstanding Thesis nomination (top 5%)","优秀毕业论文提名（前 5%）")}</p>'),
        role(e(L('South China Normal University', '华南师范大学')),
             L('BEng in Communication Engineering', '通信工程学士'),
             L('Sep 2014 – Jun 2018', '2014.09–2018.06'),
             f'<p class="cv-entry-text">{L("Outstanding Thesis","优秀毕业论文")}</p>'),
    ))

    patent_list = []
    for kind, group in groupby(patents, key=lambda x: x['kind']):
        title = L('Granted Inventions', '授权发明专利') if kind == 'grant' else L('Published Applications', '已公开发明专利申请')
        terms = {'SUSTech': L('SUSTech', '南方科技大学'), 'SYSU': L('Sun Yat-sen University', '中山大学')}
        rows = ''.join(
            f'<li><span class="cv-list-meta"><time>{row["year"]}</time> {a(row.get("sourceZh",row["source"]) if zh else row["source"],row["number"])}</span>'
            f'<div>{e(row["titleZh" if zh else "title"])}<small>{terms[row["assignee"]]}</small></div></li>' for row in group
        )
        patent_list.append(f'<h3 class="cv-subheading">{title}</h3><ul class="cv-list cv-patents">{rows}</ul>')

    awards = (
        ('2024', L('Shenzhen AI Science and Technology Progress Award', '深圳人工智能科技进步奖'),
         L('Team contributor, AI cloud platform for ophthalmic diagnosis', '“爱眼云”人工智能诊断云平台团队成员'),
         'https://saai.net.cn/wp-content/uploads/2025/03/2024%E5%B9%B4%E5%BA%A6%E7%AC%AC%E5%9B%9B%E5%B1%8A%E2%80%9C%E6%B7%B1%E5%9C%B3%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E5%A5%96%E2%80%9D%E8%8E%B7%E5%A5%96%E5%90%8D%E5%8D%95.pdf'),
        ('2023', L('Representative Algorithm in Medical AI, China', '中国医学人工智能代表性算法'),
         L('YoloCurvSeg, joint recipient with Xiaoying Tang', 'YoloCurvSeg，与唐晓颖共同入选'),
         'https://zj.people.com.cn/n2/2023/1223/c186327-40689790.html'),
        ('2021', L('MICCAI Student Travel Award', 'MICCAI 学生差旅奖'), '', ''),
        ('2020', by_id['scholar-25'][L('award','awardZh')], 'BLU-GAN · BenchCouncil FICC 2020', ''),
        ('2021–2025', L('HKU Postgraduate Scholarship', '香港大学研究生奖学金'), '', ''),
    )
    award_html = ''.join(
        f'<li><time>{date}</time><div>{a(url,label) if url else e(label)}{f"<small>{e(note)}</small>" if note else ""}</div></li>'
        for date, label, note, url in awards
    )
    paper_label = L('Paper', '论文')
    code_label = L('Code', '代码')

    def resource_code(key, label=None):
        return a(by_id[key]['code'], label or code_label)

    def resource_context(*keys):
        return ' · '.join(publication_venue(by_id[key]) for key in keys)

    def resource(name, context, description, links):
        return f'''<li>
<div class="cv-entry-head cv-resource-head"><h4>{e(name)}</h4><span>{e(context)}</span></div>
<p class="cv-resource-description">{e(description)}</p>
<p class="cv-resource-links">{' · '.join(links)}</p>
</li>'''

    resource_groups = (
        (L('Datasets and Benchmarks', '数据集与评测基准'), (
            resource(
                'HROCT-Bench / UniOCTSeg++', resource_context('unioctsegplus'),
                L('A retinal OCT layer segmentation benchmark spanning 11 datasets and eight annotation granularities. The release includes six preprocessed subsets and split files. The repository provides data access instructions and supervised and semi-supervised training scripts.',
                  '面向视网膜 OCT 层分割的统一基准，涵盖 11 个数据集和 8 种标注粒度。已开放 6 个预处理子集及数据划分文件，代码仓库提供数据获取说明和全监督、半监督训练脚本。'),
                (a('https://huggingface.co/datasets/Hal1010/HROCT-Bench', L('Open subsets', '开放子集')),
                 resource_code('unioctsegplus', L('Code and data guide', '代码与数据说明')),
                 work('unioctsegplus', paper_label))),
            resource(
                L('YoloCurvSeg Benchmark Data', 'YoloCurvSeg 基准数据'), resource_context('yolocurvseg'),
                L('Five prepared benchmarks for weakly supervised vessel and nerve segmentation, with dense masks, noisy skeleton labels, and documented data splits. The release supports comparisons across annotation budgets and imaging domains.',
                  '用于弱监督血管与神经分割的 5 个预处理基准，包含稠密掩码、含噪骨架标注和数据划分，支持比较不同标注预算及成像域下的分割表现。'),
                (a(f'{by_id["yolocurvseg"]["code"]}/tree/master/datasets', L('Data and splits', '数据与划分')),
                 work('yolocurvseg', paper_label))),
            resource(
                'SUSTech–SYSU', resource_context('sustech-sysu'),
                L('1,219 fundus photographs with exudate annotations, optic disc boxes, fovea locations, and diabetic retinopathy grades from three protocols. The shared annotations support lesion detection and comparisons across grading conventions.',
                  '1,219 张眼底照片，提供渗出物病灶标注、视盘框和中心凹位置，以及三种协议下的糖尿病视网膜病变分级，可用于病灶检测和跨分级标准评测。'),
                (a('https://figshare.com/articles/dataset/The_SUSTech-SYSU_dataset_for_automated_exudate_detection_and_diabetic_retinopathy_grading/12570770',
                   L('Dataset', '数据集')),
                 resource_code('sustech-sysu', L('Annotation guide', '标注说明')),
                 work('sustech-sysu', paper_label))),
        )),
        (L('Research Implementations and Models', '研究代码与模型'), (
            resource(
                'EyeGraph', resource_context('eyegraph'),
                L('Vision–language pretraining and instruction-tuning code for retinal image interpretation, with a knowledge-graph reasoning module for report generation and a recorded demonstration.',
                  '公开视网膜影像解读的视觉语言预训练与指令微调代码，以及支持报告生成的知识图谱推理模块和演示视频。'),
                (resource_code('eyegraph'),
                 a(f'{by_id["eyegraph"]["code"]}/blob/main/img/online_demo.mp4', L('Demo video', '演示视频')),
                 work('eyegraph', paper_label))),
            resource(
                'MF-MCM', resource_context('mfmcm'),
                L('Complementary masked pretraining for learning from multiple MRI sequences. The implementation includes pretraining, fine-tuning, and 3D evaluation for brain tumor segmentation.',
                  '利用互补掩码从多序列 MRI 学习表征，提供面向脑肿瘤分割的预训练、微调和三维评测实现。'),
                (resource_code('mfmcm'), work('mfmcm', paper_label))),
            resource(
                'DRAgent', f'{resource_context("scholar-57")} · {L("Preprint", "预印本")}',
                L('A multidisciplinary agent implementation for studying treatment planning in diabetic retinopathy. The repository includes specialist agents, an evaluation split, and quantitative scoring scripts.',
                  '面向糖尿病视网膜病变治疗方案研究的多学科智能体实现，提供专科智能体、评测划分和定量评分脚本。'),
                (resource_code('scholar-57'), work('scholar-57', paper_label))),
            resource(
                'MIRAGE', resource_context('mirage'),
                L('Medical image–text pretraining under noisy pairings. The repository provides data preparation, training configurations, and objectives for reducing the effect of mismatched image–report pairs.',
                  '面向含噪影像–文本配对的医学预训练，公开数据准备流程、训练配置和用于减弱图文错配影响的学习目标实现。'),
                (resource_code('mirage'), work('mirage', paper_label))),
            resource(
                'AniMer+ / AniMer', resource_context('animerplus', 'animer'),
                L('Family-aware reconstruction of animal pose and shape from a single image. The project page shows predictions for mammals and birds, and both versions provide training and evaluation code.',
                  '基于动物科级先验的单图三维姿态与形状重建。项目页展示哺乳类与鸟类的重建结果，两个版本均提供训练和评测实现。'),
                (a('https://animerplus.github.io/', L('Project page', '项目页')),
                 resource_code('animerplus', L('AniMer+ code', 'AniMer+ 代码')),
                 resource_code('animer', L('AniMer code', 'AniMer 代码')),
                 work('animerplus', 'AniMer+'), work('animer', 'AniMer'))),
            resource(
                'ProCNS', resource_context('procns'),
                L('Progressive prototype calibration and noise suppression for segmentation from sparse annotations. The release provides processed data links and training and evaluation commands.',
                  '通过渐进式原型校准和噪声抑制，从稀疏标注中学习分割。公开资源包含预处理数据入口及训练、评测命令。'),
                (resource_code('procns'), work('procns', paper_label))),
            resource(
                'FedLPPA / FedICRA', resource_context('fedlppa', 'fedicra'),
                L('Personalized federated segmentation across sites with different imaging distributions and weak labels. Both implementations document data preparation, client settings, and training and evaluation.',
                  '面向跨机构影像分布和弱标注差异的个性化联邦分割。两套实现均提供数据准备说明、客户端配置及训练与评测流程。'),
                (resource_code('fedlppa', L('FedLPPA code', 'FedLPPA 代码')),
                 resource_code('fedicra', L('FedICRA code', 'FedICRA 代码')),
                 work('fedlppa', 'FedLPPA'), work('fedicra', 'FedICRA'))),
            resource(
                'PRIOR', resource_context('prior'),
                L('Prototype-based local and global alignment of medical images and reports. The repository includes the pretraining implementation and a released ResNet-50 image encoder.',
                  '基于原型在局部和全局层面对齐医学影像及报告。代码仓库提供预训练实现及已发布的 ResNet-50 影像编码器权重。'),
                (resource_code('prior'),
                 a(f'{by_id["prior"]["code"]}/tree/main/pretrained', L('Encoder weights', '编码器权重')),
                 work('prior', paper_label))),
            resource(
                'AADG', resource_context('scholar-2'),
                L('Automatic augmentation search for domain generalization in retinal image segmentation. The repository includes policy search, training, and evaluation code for studying transfer to unseen acquisition domains.',
                  '面向视网膜影像分割的自动数据增强搜索，提供策略搜索、训练及评测代码，用于研究模型在未见采集域的泛化表现。'),
                (resource_code('scholar-2'), work('scholar-2', paper_label))),
        )),
        (L('Research Tools', '科研工具'), (
            resource(
                'UU Remote Ubuntu Plus', 'Ubuntu GNOME · MIT',
                L('I maintain a NetEase UU bridge for remote development, experiment monitoring, and visualization on Ubuntu. It adds canvas presets up to 4K, Chinese input and clipboard compatibility, and an option to retain terminal sessions across reconnects.',
                  '维护一套基于网易 UU 的 Ubuntu 远程桌面工具，用于远程开发、实验监控与结果可视化。提供最高 4K 的画布预设、中文输入与剪贴板兼容，以及可选的跨重连终端会话保留。'),
                (a('https://github.com/llmir/uu-remote-ubuntu-plus', L('Source code', '源代码')),
                 a('https://github.com/llmir/uu-remote-ubuntu-plus/blob/main/docs/architecture.md', L('Architecture', '系统架构')))),
        )),
    )
    resources_html = ''.join(
        f'<h3 class="cv-subheading">{e(title)}</h3><ul class="cv-resource-list">{"".join(entries)}</ul>'
        for title, entries in resource_groups
    )

    preprint = L('Preprint', '预印本')

    def edition(row):
        return f' <span class="status">{preprint}</span>' if row['status'] == 'preprint' else ''

    def citations(rows):
        return ''.join(
            f'<li><div>{work(row["id"],row[L("title","titleZh")])}'
            f'<small>{author_line(row,zh)}{author_credit(row,zh)} · {e(row.get(L("venue","venueZh"),row["venue"]))}{venue_metric(row["venue"])}'
            f'{edition(row)}</small></div></li>'
            for row in rows
        )

    bibliography = []
    for published_year, group in groupby(papers, key=lambda row: row['year']):
        rows = list(group)
        bibliography.append(
            f'<details class="cv-bib"><summary><time>{published_year}</time><span>{len(rows)} {L("publications","篇")}</span></summary><ol>{citations(rows)}</ol></details>'
        )
    grants_count = sum(1 for row in patents if row['kind'] == 'grant')
    pub_count = sum(1 for row in papers if row['status'] == 'published')
    collected = scholar.get('collectedAt') or scholar['asOf']
    metrics_strip = f'''<dl class="cv-metrics" data-scholar-profile="{e(scholar['profileId'])}" data-scholar-collected-at="{e(collected)}">
<div><dt>{L('Google Scholar Citations', 'Google Scholar 总引')}</dt><dd><strong data-scholar-value="citations">{scholar['citations']:,}</strong></dd></div>
<div><dt>{L('h-index', 'h 指数')}</dt><dd><strong data-scholar-value="hIndex">{scholar['hIndex']}</strong></dd></div>
<div><dt>{L('Peer-Reviewed Papers', '同行评审论文')}</dt><dd><strong>{pub_count}+</strong></dd></div>
<div><dt>{L('Granted Patents', '授权发明专利')}</dt><dd><strong>{grants_count}</strong></dd></div>
</dl>'''

    dl_svg = '<svg class="dl-icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12m0 0-4-4m4 4 4-4M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/></svg>'
    dl = profile.get('cvDownloads', {})

    def dl_link(key, filename, label, primary=False):
        url = dl.get(key)
        if not url:
            return ''
        cls = 'cv-dl-btn primary' if primary else 'cv-dl-btn'
        return f'<a class="{cls}" href="{e(url)}" download="{e(filename)}">{dl_svg}<span>{e(label)}</span></a>'

    def dl_pair(en_key, en_file, zh_key, zh_file, en_lbl, zh_lbl):
        if zh:
            return dl_link(zh_key, zh_file, zh_lbl, True) + dl_link(en_key, en_file, en_lbl, False)
        return dl_link(en_key, en_file, en_lbl, True) + dl_link(zh_key, zh_file, zh_lbl, False)

    resume_links = dl_pair(
        'resumeEn', 'Li_Lin_Resume_EN.pdf',
        'resumeZh', '林立_个人简历_中文.pdf',
        L('English PDF', '英文 PDF'), L('中文 PDF', '中文 PDF'),
    )
    full_links = dl_pair(
        'fullEn', 'Li_Lin_Academic_CV_EN.pdf',
        'fullZh', '林立_完整学术CV_中文.pdf',
        L('English PDF', '英文 PDF'), L('中文 PDF', '中文 PDF'),
    )
    downloads_bar = f'''<div class="cv-downloads" aria-label="{L('Download PDF versions', '下载 PDF 简历')}">
<div class="cv-dl-group"><span class="cv-dl-label">{L('2-Page Resume', '两页精炼简历')}</span><div class="cv-dl-actions">{resume_links}</div></div>
<div class="cv-dl-group"><span class="cv-dl-label">{L('Full Academic CV (4-Page)', '完整学术 CV（4 页）')}</span><div class="cv-dl-actions">{full_links}</div></div>
</div>'''

    sidebar_downloads = f'''<div class="cv-sidebar-downloads" aria-label="{L('Quick PDF download', 'PDF 快速下载')}">
<p class="cv-sidebar-title">{L('Download PDF', '下载 PDF 版本')}</p>
<div class="cv-sidebar-group"><span>{L('2-Page Resume', '两页简历')}</span><div>{resume_links}</div></div>
<div class="cv-sidebar-group"><span>{L('Full CV', '完整学术 CV')}</span><div>{full_links}</div></div>
</div>'''

    nav = (
        ('experience', L('Research Experience', '研究经历')), ('education', L('Education', '教育背景')),
        ('bibliography', L('Publications', '学术论文')), ('patents', L('Patents', '专利')),
        ('resources', L('Open Research', '开放成果')), ('service', L('Academic Service', '学术服务')),
        ('honors', L('Recognition', '学术荣誉')),
    )
    sections = {key: title for key, title in nav}
    local_nav = ''.join(a('#'+key, title) for key, title in nav)
    full_index = a(idx, L('Search all publications →', '搜索全部论文 →'))
    service_body = service_dl(review_venues, venue_metric, venue_metrics, zh)
    return header + f'''<main id="main" class="academic-cv">
<section class="cv-masthead" aria-labelledby="cv-name"><div class="container">
<div class="cv-identity">
<div><p class="cv-kicker">{L('Academic CV', '学术简历')}</p>
<h1 id="cv-name">{name} <span lang="{L('zh-CN','en')}">{L('林立','Li Lin')}</span></h1>
<p class="cv-affiliation">{e(position)} · {e(institution)}</p></div>
<div class="cv-links">
{a(profile["scholar"],"Google Scholar")}{a(profile["github"],"GitHub")}{a(profile["orcid"],"ORCID")}
{a("mailto:"+profile["primaryEmail"],L("Email","邮箱"),"cv-index-link")}
{a("mailto:"+profile["primaryEmail"],profile["primaryEmail"],"cv-print-link")}
<button class="cv-print" type="button" data-print-cv hidden>{L("Print Page","打印本页")}</button>
</div>
</div>{metrics_strip}{downloads_bar}</div></section>
<div class="container cv-layout">
<aside class="cv-sidebar"><nav class="cv-nav" aria-label="{L('CV sections','简历目录')}">{local_nav}</nav>{sidebar_downloads}</aside>
<div class="cv-content">
<section class="cv-section" aria-labelledby="experience"><h2 id="experience">{sections['experience']}</h2>{current}{doctoral}{early}</section>
<section class="cv-section" aria-labelledby="education"><h2 id="education">{sections['education']}</h2>{schools}</section>
<section class="cv-section" aria-labelledby="bibliography"><div class="section-title"><h2 id="bibliography">{sections['bibliography']}</h2>{full_index}</div>
{''.join(bibliography)}</section>
<section class="cv-section" aria-labelledby="patents"><h2 id="patents">{sections['patents']}</h2>{''.join(patent_list)}</section>
<section class="cv-section" aria-labelledby="resources"><h2 id="resources">{sections['resources']}</h2>{resources_html}</section>
<section class="cv-section" aria-labelledby="service"><h2 id="service">{sections['service']}</h2>{service_body}</section>
<section class="cv-section" aria-labelledby="honors"><h2 id="honors">{sections['honors']}</h2><ul class="cv-list">{award_html}</ul></section>
</div></div></main>{footer(zh, track_visit=True)}'''
