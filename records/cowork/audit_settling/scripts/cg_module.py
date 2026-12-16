"""Clang-resolved references inside src/composing/ (outside tests).  Run from the repository root.
Writes <out>/cg_refs.csv: one line per reference from a module function definition (or a module type
definition) to a module declaration: caller USR, caller file/line/name, line of the reference, referenced USR,
referenced spelling, kind.  And <out>/cg_defs.csv: every module function/type definition with its USR, file,
line of its name, extent, and the USRs it overrides (for virtual dispatch)."""
import clang.cindex as ci, csv, os, subprocess, sys
out = sys.argv[1]
STUB = '/home/user/settle/stubs'
A = ['-x', 'c++', '-std=c++17', '-resource-dir', '/usr/lib/llvm-18/lib/clang/18', '-Isrc', '-Isrc/composing',
     '-Isrc/engraving', '-Isrc/notation', '-I.', '-I' + STUB, '-ferror-limit=0', '-Wno-everything']
MOD = os.path.abspath('src/composing') + '/'
idx = ci.Index.create()
files = [l for l in subprocess.check_output(['git', 'ls-files', 'src/composing/'], text=True).split('\n')
         if l.endswith(('.cpp', '.h')) and '/tests/' not in l]
FUNC_KINDS = {ci.CursorKind.FUNCTION_DECL, ci.CursorKind.CXX_METHOD, ci.CursorKind.CONSTRUCTOR,
              ci.CursorKind.DESTRUCTOR, ci.CursorKind.FUNCTION_TEMPLATE, ci.CursorKind.CONVERSION_FUNCTION}
TYPE_KINDS = {ci.CursorKind.STRUCT_DECL, ci.CursorKind.CLASS_DECL, ci.CursorKind.ENUM_DECL,
              ci.CursorKind.UNION_DECL, ci.CursorKind.CLASS_TEMPLATE, ci.CursorKind.TYPE_ALIAS_DECL,
              ci.CursorKind.TYPEDEF_DECL}
REF_KINDS = {ci.CursorKind.CALL_EXPR, ci.CursorKind.DECL_REF_EXPR, ci.CursorKind.MEMBER_REF_EXPR,
             ci.CursorKind.TYPE_REF, ci.CursorKind.TEMPLATE_REF, ci.CursorKind.OVERLOADED_DECL_REF}

def inmod(c):
    return c is not None and c.location.file is not None and os.path.abspath(c.location.file.name).startswith(MOD)

def rel(c):
    return os.path.relpath(os.path.abspath(c.location.file.name))

defs, refs = {}, set()

def target_usrs(r):
    if r is None:
        return []
    if r.kind == ci.CursorKind.OVERLOADED_DECL_REF:
        n = ci.conf.lib.clang_getNumOverloadedDecls(r)
        return [ci.conf.lib.clang_getOverloadedDecl(r, i) for i in range(n)]
    return [r]

def walk(c, owner, tufile):
    for ch in c.get_children():
        if ch.location.file is None or os.path.abspath(ch.location.file.name) != tufile:
            # declarations from other files are visited from their own TU
            continue
        own = owner
        if owner is None and ch.kind == ci.CursorKind.VAR_DECL and inmod(ch) and tufile.endswith('.cpp'):
            own = 'FS:' + rel(ch)
        if ch.is_definition() and (ch.kind in FUNC_KINDS or ch.kind in TYPE_KINDS) and inmod(ch):
            u = ch.get_usr() or (ch.kind.name + ':' + rel(ch) + ':' + str(ch.location.line))
            if u not in defs:
                defs[u] = dict(usr=u, file=rel(ch), line=ch.location.line, name=ch.spelling, kind=ch.kind.name,
                               start=ch.extent.start.line, end=ch.extent.end.line,
                               virtual=('1' if ch.kind == ci.CursorKind.CXX_METHOD and ch.is_virtual_method() else ''),
                               bases=';'.join(b.referenced.get_usr() for b in ch.get_children() if b.kind == ci.CursorKind.CXX_BASE_SPECIFIER and b.referenced is not None),
                               parent=(ch.semantic_parent.get_usr() if ch.semantic_parent is not None else ''))
            own = u
        if own is not None and (ch.kind in REF_KINDS or ch.kind == ci.CursorKind.OVERLOADED_DECL_REF):
            rr = ch.referenced if ch.kind != ci.CursorKind.OVERLOADED_DECL_REF else ch
            for t in target_usrs(rr):
                if t is not None and inmod(t):
                    tu_ = t.canonical.get_usr() if t.canonical is not None else t.get_usr()
                    tu2 = t.get_usr()
                    for x in {tu_, tu2}:
                        if x and x != own:
                            refs.add((own, ch.location.line, x, t.spelling, ch.kind.name, rel(ch)))
        walk(ch, own, tufile)

bad = []
for f in files:
    tu = idx.parse(f, args=A, options=ci.TranslationUnit.PARSE_INCOMPLETE)
    walk(tu.cursor, None, os.path.abspath(f))
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'cg_defs.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, ['usr', 'file', 'line', 'name', 'kind', 'start', 'end', 'virtual', 'bases', 'parent'], lineterminator='\n')
    w.writeheader(); w.writerows(sorted(defs.values(), key=lambda d: (d['file'], d['line'])))
with open(os.path.join(out, 'cg_refs.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh, lineterminator='\n')
    w.writerow(['caller', 'line', 'callee', 'spelling', 'kind', 'file'])
    w.writerows(sorted(refs))
print('defs', len(defs), 'refs', len(refs))
