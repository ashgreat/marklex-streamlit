<style>
abbr[title] {
    border-bottom: 1px dotted;
    cursor: help;
    text-decoration: none;
}

/* Tooltip styling */
abbr[title]:hover::after {
    content: attr(title);
    position: absolute;
    left: 50%;
    transform: translateX(-50%);
    bottom: 100%;
    margin-bottom: 5px;
    padding: 4px 8px;
    color: #fff;
    background-color: #333;
    border-radius: 4px;
    font-size: 12px;
    white-space: nowrap;
}
</style>

## MarkLex

We present _MarkLex_, an innovative web application that serves a dual purpose:

1. _MarkLex_ offers a predefined lexicon for analyzing eight major marketing constructs: i) Marketing, ii) Environmental, Social, and corporate Governance (ESG), iii) Risk and security, iv) Diversity, Equity, and inclusion (DEI), v) Employee, vi) Artificial Intelligence (AI) and Data, vii) Innovation, and viii) Investor Focus. Within these dimensions, our lexicon encompasses various sub-dimensions, such as customer satisfaction, branding, product/service, advertising, and promotion, which are crucial constructs in the field of marketing. We developed this lexicon by training a domain-specific [word2vec](https://en.wikipedia.org/wiki/Word2vec) model using text extracted from 13,312 unique firms' Securities and Exchange Commission's (SEC) Edgar Database, the Electronic Data Gathering, Analysis, and Retrieval system ([EDGAR](https://www.sec.gov/edgar/search-and-access)) filings for 23 years. The lexicon corresponds to about 543,747,600 sentences, which makes the textual corpus exhaustive and diverse. Our lexicon has undergone meticulous and iterative curation, extensive validation, and post-validation, achieving an impressive overall accuracy rate of 94% and an F1 score* of 89%.
2. _MarkLex_ integrates two domain-trained word embeddings models. A user can enter a seed word as input, and the model will produce a ranked list of words associated with the seed word. Subsequently, a user reviews the top-ranked words and selects those to be incorporated into the semantic lexicon.This unique feature empowers users to build a lexicon beyond predefined categories effortlessly. Our tool addresses the challenges faced by marketing academics in manually curating dictionaries, providing an efficient alternative that expedites the initial word list preparation through a meticulously curated lexicon that combines an automated approach with expert human judgment and rigorous validation.

<hr style="border: none; border-top: 1px solid #666; margin: 1.5rem 0;">

*The F1 score ranges from 0 to 1, where 1 indicates perfect precision and recall, and 0 means that either precision or recall is zero. It is particularly useful in situations where there is an imbalance between the classes, as it considers both false positives and false negatives.
