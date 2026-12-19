---
title: "Cultural Moment Benchmark: Evaluating Video Cultural Reasoning and Grounding in Southeast Asia"
collection: publications
permalink: /publications/cultural-moment/
excerpt: "Three-stage video probes of cultural understanding across Southeast Asia: naming a concept, recognizing it among unlabeled video moments, and locating its sub-events in time. EMNLP 2026 (oral)."
date: 2026-10-25
venue: "EMNLP 2026 (Main Conference, oral)"
citation_venue: "EMNLP 2026"
theme: cultural-multimodal
status: published
findings:
  - "306 expert-curated cultural concepts from seven Southeast Asia countries across five categories, evaluated over 624 videos in a 3-stage by 3-mode framework."
  - "Cultural understanding is scored as three separate abilities, naming, recognition and temporal localization, and they do not compose: even the strongest closed-source models clear all three stages for fewer than 30% of concepts."
  - "A 14-rater human study shows the knowledge required is country-specific, not regional. A rater from one Southeast Asia country is not a proxy for the region."
  - "Accepted at the EMNLP 2026 Main Conference (15.4% acceptance rate) and selected for an oral presentation (2.7% acceptance rate)."
selected: 1
teaser: "teasers/cultural-moment.webp"
doi: "10.18653/2026.emnlp-main.1913"
pdfurl: "https://aclanthology.org/2026.emnlp-main.1913.pdf"
authors:
  - "Burak Satar"
  - "Zhixin Ma"
  - "Cheng Yu-Tong"
  - "Huy Hoang Tran"
  - "Phuong Anh Nguyen"
  - "Chong-Wah Ngo"
links:
  - label: "Paper (ACL)"
    url: "https://aclanthology.org/2026.emnlp-main.1913/"
  - label: "arXiv"
    url: "https://arxiv.org/abs/2608.23065"
  - label: "Project site"
    url: "https://culturalmoment-benchmark.github.io/"
bibtex: |
  @inproceedings{satar-etal-2026-cultural,
      title = "Cultural Moment Benchmark: Evaluating Video Cultural Reasoning and Grounding in {S}outheast {A}sia",
      author = "Satar, Burak  and
        Ma, Zhixin  and
        Yu-Tong, Cheng  and
        Tran, Huy Hoang  and
        Nguyen, Phuong Anh  and
        Ngo, Chong-Wah",
      editor = "Lee, Hung-Yi  and
        Dev, Sunipa  and
        Li, Junyi Jessy  and
        Elliott, Desmond",
      booktitle = "Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing",
      month = oct,
      year = "2026",
      address = "Budapest, Hungary",
      publisher = "Association for Computational Linguistics",
      url = "https://aclanthology.org/2026.emnlp-main.1913/",
      doi = "10.18653/2026.emnlp-main.1913",
      pages = "43574--43607",
      ISBN = "979-8-89176-459-0"
  }
---

**Burak Satar**, Zhixin Ma, Cheng Yu-Tong, Huy Hoang Tran, Phuong Anh Nguyen, Chong-Wah Ngo

*Three-stage video probes of cultural understanding across Southeast Asia: naming a concept, recognizing it among unlabeled video moments, and locating its sub-events in time.*

{% include pub-links.html %}

{% include key-findings.html %}

<img src="/images/cultural-moment-teaser.webp" alt="The CMB three-stage probe of one cultural concept: Stage 1 naming among four candidates, Stage 2 recognition among four video moments, Stage 3 free-form temporal localization on a different video." width="600" loading="lazy"/>

## What it covers

306 expert-curated concepts from seven Southeast Asian countries across five categories, evaluated over 624 videos in a 3-stage &times; 3-mode framework. Cultural understanding is scored as three separate abilities rather than one number, and the abilities do not compose: even the strongest closed-source models clear all three stages for fewer than 30% of concepts, and a 14-rater human study shows the knowledge required is country-specific, not regional.

Try the interactive walkthrough on the [project page](https://culturalmoment-benchmark.github.io/), where the leaderboard and challenge details also live. The paper was presented as an oral at the EMNLP 2026 Main Conference (2.7% acceptance rate) and is in the [ACL Anthology](https://aclanthology.org/2026.emnlp-main.1913/).

## Related

It builds on [Seeing Culture](/publications/seeing-culture/) (EMNLP 2025), which
asks the same two-stage question, reason about a cultural artifact then ground
it in the image, of still images rather than video. Cultural Moment carries the
visual-option design into video and adds free-form temporal localization.

{% include bibtex.html %}
