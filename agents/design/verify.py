"""Static regression test for these two small fixtures only. Never executes scripts."""
from html.parser import HTMLParser
from pathlib import Path
import json


class Snapshot(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.elements = []
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.elements.append([tag, dict(attrs), ''])

    def handle_data(self, text):
        if self.elements:
            self.elements[-1][2] += text.strip()

    def element(self, tag):
        matches = [item for item in self.elements if item[0] == tag]
        if len(matches) != 1:
            return {}, ''
        return matches[0][1:]


def evaluate(text):
    page = Snapshot(text)
    field, _ = page.element('input')
    label, name = page.element('label')
    button, action = page.element('button')
    paragraphs = [item[2] for item in page.elements if item[0] == 'p']
    refs = [item for item in page.elements if item[1].get('id') == field.get('aria-describedby', '!')]
    return {
        'selection': 'Wednesday 7 April · Desk 6' in paragraphs,
        'input_preserved': field.get('value') == 'sam.example.org',
        'visible_label': bool(field.get('id')) and label.get('for') == field['id'] and 'Email address' in name,
        'required': 'required' in field and 'required' in name,
        'email_semantics': field.get('type') == 'email' and field.get('autocomplete') == 'email',
        'linked_fix': field.get('aria-invalid') == 'true' and len(refs) == 1 and
                      refs[0][0] == 'p' and 'sam@example.org' in refs[0][2],
        'action': button.get('type') == 'submit' and action == 'Check email address',
        'status': any(attrs.get('role') == 'status' for _, attrs, _ in page.elements),
        'scope': any('No booking was made.' in p for p in paragraphs)
    }


if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    before, after = [(root / file).read_text(encoding='utf-8') for file in ('before.html', 'after.html')]
    old, new = evaluate(before), evaluate(after)
    if {k for k, ok in old.items() if ok} != {'selection', 'input_preserved'} or not all(new.values()):
        raise SystemExit('unexpected fixture results')
    mutations = {
        'selection': ('Desk 6', 'Desk 8'),
        'input_preserved': ('sam.example.org', 'sam.other.org'),
        'visible_label': ('for="address"', 'for="missing"'),
        'required': ('required value', 'value'),
        'email_semantics': ('autocomplete="email"', ''),
        'linked_fix': ('aria-describedby="problem"', 'aria-describedby="absent"'),
        'action': ('Check email address</button>', 'OK</button>'),
        'status': ('role="status"', ''),
        'scope': ('No booking was made.', 'Booking confirmed.')
    }
    for key, (source, replacement) in mutations.items():
        failures = {k for k, ok in evaluate(after.replace(source, replacement)).items() if not ok}
        if failures != {key}:
            raise SystemExit(f'{key} mutation failed: {failures}')
    print(json.dumps(dict(before=old, after=new, mutations_detected=len(mutations)), indent=2))
