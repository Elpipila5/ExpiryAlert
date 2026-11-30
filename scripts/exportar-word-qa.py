"""Exporta sin resumir los dos Markdown de ExpiryAlert y valida el contenido."""
from pathlib import Path
import json, os, re, subprocess, difflib, hashlib, zipfile
from urllib.parse import urljoin
import xml.etree.ElementTree as ET
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path.cwd()
OUT = ROOT / 'docs/entrega/word'
QA = ROOT / 'qa/word-expiryalert'
OUT.mkdir(parents=True, exist_ok=True)
QA.mkdir(parents=True, exist_ok=True)
SOURCE_REF = '06a49417bcab4a540c0b7148e50e8efcb0dda2f2'
SOURCES = [
    ('docs/entrega/reporte-tecnico.md', 'Reporte_Tecnico_ExpiryAlert'),
    ('docs/entrega/manual-usuario.md', 'Manual_Usuario_ExpiryAlert'),
]

def cmd(*args):
    return subprocess.check_output([str(a) for a in args], text=True)

def node(tag, attrs=None):
    el = OxmlElement(tag)
    for k, v in (attrs or {}).items(): el.set(qn(k), str(v))
    return el

def reference(title, path):
    with path.open('wb') as ref_file:
        subprocess.run(['pandoc', '--print-default-data-file=reference.docx'], stdout=ref_file, check=True)
    doc = Document(path)
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Cm(2)
    sec.header_distance = sec.footer_distance = Cm(.8)
    for name in ['Normal', 'Body Text', 'First Paragraph', 'Compact']:
        if name not in doc.styles: continue
        style = doc.styles[name]
        style.font.name = 'Arial'
        style.font.size = Pt(11)
        style.font.color.rgb = RGBColor.from_string('243631')
        style.paragraph_format.space_after = Pt(6)
        style.paragraph_format.line_spacing = 1.1
        style.paragraph_format.widow_control = True
    for n, size in [(1, 20), (2, 14), (3, 12)]:
        s = doc.styles[f'Heading {n}']
        s.font.name = 'Arial'
        s.font.size = Pt(size)
        s.font.bold = True
        s.font.color.rgb = RGBColor.from_string('126D63')
        fonts = s.element.get_or_add_rPr().rFonts
        if fonts is not None:
            for attr in ['w:asciiTheme','w:hAnsiTheme','w:eastAsiaTheme','w:cstheme']:
                fonts.attrib.pop(qn(attr), None)
        s.paragraph_format.space_before = Pt(14 if n > 1 else 0)
        s.paragraph_format.space_after = Pt(7 if n > 1 else 16)
        s.paragraph_format.keep_with_next = True
        s.paragraph_format.keep_together = True
    if 'Hyperlink' in doc.styles:
        doc.styles['Hyperlink'].font.color.rgb = RGBColor.from_string('126D63')
    p = sec.header.paragraphs[0]
    run = p.add_run(title)
    run.font.name, run.font.size = 'Arial', Pt(8)
    run.font.color.rgb = RGBColor.from_string('60746D')
    p.paragraph_format.space_after = Pt(3)
    p._p.get_or_add_pPr().append(node('w:pBdr'))
    p._p.pPr.find(qn('w:pBdr')).append(node('w:bottom', {'w:val':'single','w:sz':5,'w:color':'C9E6DF'}))
    p = sec.footer.paragraphs[0]
    p.alignment = 2
    for text in ['Pág. ', '']:
        if text: p.add_run(text)
    p._p.append(node('w:fldSimple', {'w:instr':'PAGE'}))
    p.add_run(' de ')
    p._p.append(node('w:fldSimple', {'w:instr':'NUMPAGES'}))
    for r in p.runs:
        r.font.name, r.font.size = 'Arial', Pt(8)
        r.font.color.rgb = RGBColor.from_string('60746D')
    doc.save(path)

def text_content(x):
    if isinstance(x, list): return ''.join(text_content(v) for v in x)
    if not isinstance(x, dict): return ''
    t, c = x.get('t'), x.get('c')
    if t == 'Str': return c
    if t in ['Space', 'SoftBreak', 'LineBreak']: return ' '
    if t in ['Code', 'Math']: return c[-1]
    if t == 'CodeBlock': return c[-1] + '\n'
    if t in ['Link', 'Image']: return text_content(c[1])
    if t in ['Para', 'Plain', 'Header']: return text_content(c) + '\n'
    return text_content(c) if c is not None else ''.join(text_content(v) for v in x.values())

def nodes(x, kind):
    found = []
    if isinstance(x, dict):
        if x.get('t') == kind: found.append(x)
        for value in x.values(): found.extend(nodes(value, kind))
    elif isinstance(x, list):
        for value in x: found.extend(nodes(value, kind))
    return found

def norm(text): return re.sub(r'\s+', ' ', text).strip()

report = {'source_commit': SOURCE_REF, 'documents': []}
for source_path, name in SOURCES:
    source = ROOT / source_path
    content = source.read_text()
    # Esta comprobación impide exportar silenciosamente otra revisión.
    assert content == cmd('git', 'show', f'{SOURCE_REF}:{source_path}'), source_path
    title = content.splitlines()[0].lstrip('# ').strip()
    ref = QA / f'{name}-reference.docx'
    reference(title, ref)
    source_url = f'https://github.com/Elpipila5/ExpiryAlert/blob/{SOURCE_REF}/{source_path}'
    source_ast = json.loads(cmd('pandoc', '-f', 'gfm', '-t', 'json', source))
    link_map = {}
    for link in nodes(source_ast['blocks'], 'Link'):
        target = link['c'][-1][0]
        link_map[target] = urljoin(source_url, target)
    lua = QA / f'{name}-links.lua'
    lua.write_text('local links = ' + '{' + ','.join(
        '[' + json.dumps(k, ensure_ascii=False) + ']=' + json.dumps(v, ensure_ascii=False)
        for k, v in link_map.items()) + '}\nfunction Link(el)\n el.target = links[el.target] or el.target\n return el\nend\n')
    out = OUT / f'{name}.docx'
    subprocess.run(['pandoc', '-f', 'gfm', '-t', 'docx', '--standalone',
        '--reference-doc='+str(ref), '--lua-filter='+str(lua),
        '--metadata=lang:es-MX', str(source), '-o', str(out)], check=True)
    before_ast = json.loads(cmd('pandoc', '-f', 'docx', '-t', 'json', out))
    print('TABLES_SOURCE '+name+' '+json.dumps([norm(text_content(t)) for t in nodes(source_ast['blocks'],'Table')],ensure_ascii=False))
    print('TABLES_BEFORE '+name+' '+json.dumps([norm(text_content(t)) for t in nodes(before_ast['blocks'],'Table')],ensure_ascii=False))
    doc = Document(out)
    doc.core_properties.title = title
    doc.core_properties.subject = source_url
    doc.core_properties.author = 'ExpiryAlert'
    for style in ['Source Code', 'Verbatim Char']:
        if style in doc.styles:
            doc.styles[style].font.name = 'Liberation Mono'
            doc.styles[style].font.size = Pt(9)
    for table in doc.tables:
        table.autofit = False
        table.style = 'Table Grid'
        widths = [Cm(4.5), Cm(12.5)] if len(table.columns) == 2 else [Cm(17/len(table.columns))] * len(table.columns)
        for col, width in zip(table.columns, widths): col.width = width
        for i, row in enumerate(table.rows):
            row._tr.get_or_add_trPr().append(node('w:cantSplit'))
            if i == 0: row._tr.trPr.append(node('w:tblHeader'))
            for cell, width in zip(row.cells, widths):
                cell.width = width
                pr = cell._tc.get_or_add_tcPr()
                fill = '126D63' if i == 0 else ('F1F8F5' if i % 2 else 'FFFFFF')
                pr.append(node('w:shd', {'w:fill':fill}))
                mar = node('w:tcMar')
                for side in ['top','left','bottom','right']:
                    mar.append(node('w:'+side, {'w:w':90,'w:type':'dxa'}))
                pr.append(mar)
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(3)
                    p.paragraph_format.keep_with_next = i == 0
                    for r in p.runs:
                        r.font.size = Pt(10)
                        if i == 0:
                            r.font.bold = True
                            r.font.color.rgb = RGBColor(255,255,255)
    doc.settings.element.append(node('w:updateFields', {'w:val':'true'}))
    doc.save(out)
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None
        for part in z.namelist():
            if part.endswith('.xml') or part.endswith('.rels'): ET.fromstring(z.read(part))
    word_ast = json.loads(cmd('pandoc', '-f', 'docx', '-t', 'json', out))
    expected = norm(text_content(source_ast['blocks']))
    actual = norm(text_content(word_ast['blocks']))
    if expected != actual:
        (QA / f'{name}-esperado.txt').write_text(expected)
        (QA / f'{name}-obtenido.txt').write_text(actual)
        print('\n'.join(difflib.unified_diff(expected.split(), actual.split(), n=4))[:12000])
        raise AssertionError('Texto distinto: '+name)
    expected_links = [link_map[x['c'][-1][0]] for x in nodes(source_ast['blocks'], 'Link')]
    actual_links = [x['c'][-1][0] for x in nodes(word_ast['blocks'], 'Link')]
    assert actual_links == expected_links, (name, expected_links, actual_links)
    assert len(nodes(source_ast['blocks'], 'Table')) == len(nodes(word_ast['blocks'], 'Table'))
    expected_tables = [norm(text_content(t)) for t in nodes(source_ast['blocks'],'Table')]
    actual_tables = [norm(text_content(t)) for t in nodes(word_ast['blocks'],'Table')]
    print('TABLES_AFTER '+name+' '+json.dumps(actual_tables,ensure_ascii=False))
    assert actual_tables == expected_tables, 'Contenido fuera de tablas: '+name
    subprocess.run(['libreoffice', '-env:UserInstallation=file:///tmp/expiryalert-word-lo',
        '--headless', '--convert-to', 'pdf', '--outdir', str(QA), str(out)], check=True, timeout=120)
    pdf = QA / f'{name}.pdf'
    assert pdf.is_file()
    info = cmd('pdfinfo', pdf)
    pages = int(re.search(r'^Pages:\s*(\d+)', info, re.M).group(1))
    boxes = QA / f'{name}-bbox.html'
    subprocess.run(['pdftotext', '-bbox', str(pdf), str(boxes)], check=True)
    xml = ET.parse(boxes).getroot()
    pdf_pages = xml.findall('.//{http://www.w3.org/1999/xhtml}page')
    assert len(pdf_pages) == pages
    for page in pdf_pages:
        words = page.findall('{http://www.w3.org/1999/xhtml}word')
        assert len(' '.join(w.text or '' for w in words)) > 30, 'Página vacía'
        w, h = float(page.get('width')), float(page.get('height'))
        for word in words:
            assert 0 <= float(word.get('xMin')) < float(word.get('xMax')) <= w + .5
            assert 0 <= float(word.get('yMin')) < float(word.get('yMax')) <= h + .5
    subprocess.run(['pdftoppm', '-r', '100', '-png', str(pdf), str(QA/name)], check=True)
    report['documents'].append({
        'source':source_path, 'source_sha256':hashlib.sha256(content.encode()).hexdigest(),
        'docx':out.relative_to(ROOT).as_posix(), 'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),
        'bytes':out.stat().st_size, 'pages':pages, 'text_matches':True,
        'tables':len(nodes(word_ast['blocks'],'Table')), 'links':len(actual_links),
        'all_links_match':True, 'ooxml_valid':True, 'no_blank_pages':True,
        'text_within_page':True
    })
    ref.unlink(); lua.unlink(); boxes.unlink()
(QA/'verificacion.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(report, ensure_ascii=False, indent=2))
