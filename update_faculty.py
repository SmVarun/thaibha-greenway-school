import re

file_path = r'c:\Users\smvar\Desktop\ThaibhaGreenwaySchool\faculty.html'

with open(file_path, 'r', encoding='utf-8') as f:
    html = f.read()

# PGT and TGT
regex_tgt_pgt = r'<div class=\"faculty-card p-0 overflow-hidden\" data-aos=\"fade-up\"( data-aos-delay=\"\d+\")?>\s*<div class=\"faculty-photo text-2xl\"[^>]*>.*?</div>\s*<div class=\"p-5\">\s*<div class=\"font-semibold text-gray-900\">(.*?)</div>\s*<div class=\"text-forest-700 text-xs font-semibold mt-0\.5\">(.*?)</div>\s*<div class=\"text-gray-400 text-xs mt-1\">(.*?) &middot; (.*?)</div>\s*</div>\s*</div>'
regex_tgt_pgt_dot = r'<div class=\"faculty-card p-0 overflow-hidden\" data-aos=\"fade-up\"( data-aos-delay=\"\d+\")?>\s*<div class=\"faculty-photo text-2xl\"[^>]*>.*?</div>\s*<div class=\"p-5\">\s*<div class=\"font-semibold text-gray-900\">(.*?)</div>\s*<div class=\"text-forest-700 text-xs font-semibold mt-0\.5\">(.*?)</div>\s*<div class=\"text-gray-400 text-xs mt-1\">(.*?) · (.*?)</div>\s*</div>\s*</div>'

def replace_pgt_tgt(m):
    delay = m.group(1) or ''
    name = m.group(2)
    subject = m.group(3)
    qual = m.group(4)
    exp = m.group(5)
    
    return f'''<div class="bg-white border border-gray-100 rounded-xl p-5 shadow-sm hover:shadow-md transition-shadow" data-aos="fade-up"{delay}>
            <div class="font-bold text-gray-900 text-lg">{name}</div>
            <div class="text-forest-600 font-medium text-sm mt-1">{subject}</div>
            <div class="flex flex-col gap-1.5 mt-3 text-sm text-gray-600">
              <div class="flex items-center gap-2"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" data-lucide="graduation-cap" class="lucide lucide-graduation-cap w-4 h-4 text-gray-400"><path d="M21.42 10.922a2 2 0 0 0-.019-3.838L12.83 4.43a2 2 0 0 0-1.66 0L2.6 7.08a2 2 0 0 0 0 3.832l8.57 3.698a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/></svg> {qual}</div>
              <div class="flex items-center gap-2"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" data-lucide="briefcase" class="lucide lucide-briefcase w-4 h-4 text-gray-400"><path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/></svg> {exp} Experience</div>
            </div>
          </div>'''

new_html = re.sub(regex_tgt_pgt_dot, replace_pgt_tgt, html, flags=re.DOTALL)

# Leadership Regex:
regex_leadership = r'<div class=\"faculty-card flex gap-5 p-6\" data-aos=\"fade-up\"( data-aos-delay=\"\d+\")?>\s*<div class=\"faculty-photo[^\"]*\"[^>]*>.*?</div>\s*<div>\s*<div class=\"font-serif text-xl font-bold text-gray-900\">(.*?)</div>\s*<div class=\"text-forest-700 font-semibold text-sm mt-0\.5\">(.*?)</div>\s*<div class=\"text-gray-500 text-sm mt-1\">(.*?)</div>\s*<div class=\"flex items-center gap-1\.5 text-xs text-gray-400 mt-1\.5\"><i data-lucide=\"briefcase\"\s*class=\"w-3\.5 h-3\.5\"></i>(.*?)</div>\s*<div class=\"flex flex-wrap gap-2 mt-3\">.*?</div>\s*</div>\s*</div>'

def replace_leadership(m):
    delay = m.group(1) or ''
    name = m.group(2)
    title = m.group(3)
    qual = m.group(4)
    exp = m.group(5).strip()
    
    return f'''<div class="bg-white border border-gray-100 rounded-xl p-6 shadow-sm hover:shadow-md transition-shadow" data-aos="fade-up"{delay}>
            <div class="font-bold text-gray-900 text-lg">{name}</div>
            <div class="text-forest-600 font-medium text-sm mt-1">{title}</div>
            <div class="flex flex-col gap-1.5 mt-4 text-sm text-gray-600">
              <div class="flex items-center gap-2"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" data-lucide="graduation-cap" class="lucide lucide-graduation-cap w-4 h-4 text-gray-400"><path d="M21.42 10.922a2 2 0 0 0-.019-3.838L12.83 4.43a2 2 0 0 0-1.66 0L2.6 7.08a2 2 0 0 0 0 3.832l8.57 3.698a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/></svg> {qual}</div>
              <div class="flex items-center gap-2"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" data-lucide="briefcase" class="lucide lucide-briefcase w-4 h-4 text-gray-400"><path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/></svg> {exp}</div>
            </div>
          </div>'''

new_html = re.sub(regex_leadership, replace_leadership, new_html, flags=re.DOTALL)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_html)

print("Updated HTML!")
