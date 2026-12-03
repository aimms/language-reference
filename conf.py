"""Sphinx configuration of Language Reference.

Only what is particular to this site. Everything else (extensions, intersphinx,
linkcheck, spelling, analytics, the theme options) is shared by all aimms help sites
and lives in sphinx-aimms-theme (sphinx_aimms_theme/site.py): change it there, for
every site at once. The pipeline fails on anything else in this file.
"""
from sphinx_aimms_theme.site import site_config

globals().update(site_config(
    title='Language Reference',
    url='https://documentation.aimms.com/language-reference/',
    parent_site='https://documentation.aimms.com/',
    home_page_title='AIMMS Language Reference',
    home_page_description='Find all AIMMS modeling language descriptions and constructs',
    home_search_suggestions='Set declaration, Parameter declaration, Constraint, Mathematical program, Units, Benders',
    section_icons={
        'preface/index': 'preface',
        'preliminaries/index': 'start',
        'non-procedural-language-components/index': 'braces',
        'procedural-language-components/index': 'flow',
        'sparse-execution/index': 'sparse',
        'optimization-modeling-components/index': 'target',
        'data-communication-components/index': 'exchange',
        'advanced-language-components/index': 'plus',
        'appendices/index': 'appendix',
    },
    numbered_figures=True,
    repo_url='https://github.com/aimms/language-reference',
    bibtex_bibfiles=[
        'appendices/bibbase.bib',
    ],
    # the whole tree in every page made the site too big for GitLab Pages (rtd default before 1.5)
    menu_collapsed=True,
))
