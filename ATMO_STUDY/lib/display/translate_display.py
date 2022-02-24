#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This module handles translation of display texts automatically
"""

import os
from pathlib import Path
import xml.etree.ElementTree as ET
import xmltodict
import json
import copy
from translate import Translator

# Authorship information
__author__ = "Antoine Brichot"
__credits__ = ["Antoine Brichot, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Antoine Brichot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"


current_path = Path.cwd()
WIND_STUDY_path = Path(current_path).parents[2]
setup_path = Path(WIND_STUDY_path, "SETUP_my_ROOF.xml")

tree = ET.parse(str(setup_path))
root = tree.getroot()
name = root.attrib["name"]
package = root.find('display')
package_parameters = package.find('parameters').attrib

# Handling translations
lang = package_parameters["lang"]

secret = '2b9bf5a4-e080-4d3e-dc43-8b7e2d2823b7:fx'
from_lang = 'fr'
to_lang = 'en'
translator = Translator(to_lang, from_lang, provider='deepl', secret_access_key=secret)

from_xml = open('./locale/fr.xml')
from_dict = xmltodict.parse(from_xml.read(), xml_attribs=True)
from_xml.close()

try:
    print('Translation exists, completing...')
    to_xml = open('./locale/' + to_lang + '.xml')
    to_dict = xmltodict.parse(to_xml.read(), xml_attribs=True)
    to_xml.close()

    os.remove('./locale/' + to_lang + '.xml')

    added_keys = 0
    for key in from_dict['lang_dict'].keys():
        if key not in to_dict['lang_dict'].keys():
            if key[0] != '@':
                translated_prop = translator.translate(from_dict['lang_dict'][key])
                print(from_dict['lang_dict'][key] + ' --> ' + translated_prop)
                to_dict['lang_dict'][key] = translated_prop
                added_keys += 1

    with open('./locale/' + to_lang + '.xml', mode='w') as to_xml:
        print(xmltodict.unparse(to_dict, pretty=True), file=to_xml)
        to_xml.close()

    if added_keys == 0:
        print("Translation is already up to date !")
    else:
        print('Successfully translated ' + str(added_keys) + ' more items !')

except FileNotFoundError:
    print('No translation available, file is being created...')
    to_dict = copy.deepcopy(from_dict)
    to_dict['lang_dict']['@lang'] = to_lang

    added_keys = 0
    for key in from_dict['lang_dict'].keys():
        if key[0] != '@':
            translated_prop = translator.translate(from_dict['lang_dict'][key])
            print(from_dict['lang_dict'][key] + ' --> ' + translated_prop)
            to_dict['lang_dict'][key] = translated_prop
            added_keys += 1

    with open('./locale/' + to_lang + '.xml', mode='w') as to_xml:
        print(xmltodict.unparse(to_dict, pretty=True), file=to_xml)
        to_xml.close()

    print('Successfully translated ' + str(added_keys) + ' items !')
