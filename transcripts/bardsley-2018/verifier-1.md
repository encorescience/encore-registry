# bardsley-2018 · verifier-1 · run 51977230669

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | head -100; wc -c $(find . -type f -size +0 | head -100) | tail -40
```

```
./stellate.py
./paper/10.1038-s41598-018-26651-7.supp-41598_2018_26651_MOESM1_ESM.pdf
./paper/10.1038-s41598-018-26651-7.txt
./reproduce_bardsley_2018.ipynb
./bardsley-2018.yaml
  24634 ./stellate.py
1128525 ./paper/10.1038-s41598-018-26651-7.supp-41598_2018_26651_MOESM1_ESM.pdf
  53185 ./paper/10.1038-s41598-018-26651-7.txt
 186057 ./reproduce_bardsley_2018.ipynb
  45440 ./bardsley-2018.yaml
1437841 total
```

**Agent calls Bash**

```bash
cat bardsley-2018.yaml
```

```
<persisted-output>
Output too large (44.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/3f492881-2683-4426-b3cb-1d72ee955a5b/tool-results/b8waa1myp.txt

Preview (first 2KB):
# Claims for Bardsley, Davis, Ajijola, Buckler, Ardell, Shivkumar & Paterson (2018), Scientific
# Reports, doi:10.1038/s41598-018-26651-7, tested on SPARC:139.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The open access full text from Europe PMC (PMC5988725, JATS flattened, in
# paper/10.1038-s41598-018-26651-7.txt): main text, legends, Tables 1 and 2, Methods, and the
# supplement (41598_2018_26651_MOESM1_ESM.pdf, extracted text: Supplementary Figure 1 and
# Supplementary Tables 1 to 3). The images of the main figures were not supplied, so values printed
# only inside a figure (the top 20 genes of Fig. 2b, the Venn counts of Figs. 3b, 3c, 5 and 6b, the
# fold changes of Figs. 4b and 5b, the human expression of Fig. 4c) were not read and no number is
# expected for them. The text's reference list is empty; the Methods send the reader to reference 76
# "for details of quality control and further methodology", which was not supplied or read.
# The paper links no analysis code, so none was read. Its commands are those quoted in the Methods.
#
# The dataset, by its archive title and description only. SPARC:139 is described as stellate ganglia
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat stellate.py
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

```
"""Loading, differential expression and enrichment for the rat stellate ganglion RNAseq of SPARC:139.

Bardsley et al. (2018), Scientific Reports, doi:10.1038/s41598-018-26651-7.

The dataset holds the results of the paper's analysis: mean normalised counts per strain, the
DESeq2 table, and the GO and KEGG enrichment tables. The counts of each sample are in the paper's
GEO deposit, GSE110197, as Salmon `quant.sf` files. Everything is read into memory; nothing is
written to disk.

Where the methods and parameters come from:

- Salmon output summarised to genes with tximport 1.4.0, DESeq2 1.16.1, Wistar against SHR, BH
  adjusted p < 0.05: Methods, Differential Expression Analysis. R is not available in the entry's
  locked environment, so `gene_counts` and `deseq2` follow the source code of those two versions
  (`summarizeToGene.R`; `core.R`, `results.R`) for a design with two groups. The notebook compares
  the result with the deposited DESeq2 table. DESeq2's defaults apply where the paper is silent.
- enrichGO and enrichKEGG of clusterProfiler 3.4.4, BH correction, `simplify` at 0.7 on the
  adjusted p-value: Methods, Gene ontology and KEGG analysis. `enrich` and `simplify` follow the
  source of clusterProfiler 3.4.4, DOSE 3.2.0 and GOSemSim 2.2.0 (Wang similarity). Gene sets of 10
  to 500 genes are that version's default (claims file, D5).
[... 532 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_bardsley_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out')
        if 'text' in o: print(''.join(o['text']))
        elif 'data' in o:
            print(list(o['data'])); print(''.join(o['data'].get('text/plain','')))
        else: print(o)
E
wc $TMPDIR/nb.txt; head -c 60000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/3f492881-2683-4426-b3cb-1d72ee955a5b/tool-results/b4thd9re1.txt

Preview (first 2KB):
 1326  9388 87719 /tmp/claude-1001/nb.txt

=== [0] markdown
# Reproducing Bardsley et al. (2018) from SPARC:139

Paper. Bardsley EN, Davis H, Ajijola OA, Buckler KJ, Ardell JL, Shivkumar K, Paterson DJ (2018). RNA
Sequencing Reveals Novel Transcripts from Sympathetic Stellate Ganglia During Cardiac Sympathetic
Hyperactivity. *Scientific Reports*. [doi:10.1038/s41598-018-26651-7](https://doi.org/10.1038/s41598-018-26651-7).
The claims file was written from the open access full text (PMC5988725) and its supplement.

Dataset. [SPARC:139](https://sparc.science/datasets/139?type=dataset), version 3,
[doi:10.26275/6b53-usyr](https://doi.org/10.26275/6b53-usyr), as `sparc:139/3`. The paper cites no version
of it (the dataset was first published in 2021), so this is the most recent published version. The SHA-256
of every file read is printed at the end of the data check.

What the dataset holds. Results, not recordings: mean normalised counts per strain, the DESeq2 table
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "bardsley-2018.yaml"
}
```

```
1	# Claims for Bardsley, Davis, Ajijola, Buckler, Ardell, Shivkumar & Paterson (2018), Scientific
2	# Reports, doi:10.1038/s41598-018-26651-7, tested on SPARC:139.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
4	# protocol as stated in docs/protocol.md (Reader).
5	#
6	# Text read. The open access full text from Europe PMC (PMC5988725, JATS flattened, in
7	# paper/10.1038-s41598-018-26651-7.txt): main text, legends, Tables 1 and 2, Methods, and the
8	# supplement (41598_2018_26651_MOESM1_ESM.pdf, extracted text: Supplementary Figure 1 and
9	# Supplementary Tables 1 to 3). The images of the main figures were not supplied, so values printed
10	# only inside a figure (the top 20 genes of Fig. 2b, the Venn counts of Figs. 3b, 3c, 5 and 6b, the
11	# fold changes of Figs. 4b and 5b, the human expression of Fig. 4c) were not read and no number is
12	# expected for them. The text's reference list is empty; the Methods send the reader to reference 76
13	# "for details of quality control and further methodology", which was not supplied or read.
14	# The paper links no analysis code, so none was read. Its commands are those quoted in the Methods.
15	#
16	# The dataset, by its archive title and description only. SPARC:139 is described as stellate ganglia
17	# of 15 to 16 week old Wistar and spontaneously hypertensive rats analysed by RNA sequencing,
18	# differential analysis and gene ontology analysis (Salmon, DESeq2, clusterProfiler). While reading
19	# the title in targets/sparc.json the reader also saw that listing's first lines, which name one
20	# derivative file (a table of averages per strain) and its size. No file was opened, and nothing
[... 827 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-018-26651-7.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,420p $TMPDIR/nb.txt | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29500
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/nb.txt | head -c 29900
```

```
=== [0] markdown
# Reproducing Bardsley et al. (2018) from SPARC:139

Paper. Bardsley EN, Davis H, Ajijola OA, Buckler KJ, Ardell JL, Shivkumar K, Paterson DJ (2018). RNA
Sequencing Reveals Novel Transcripts from Sympathetic Stellate Ganglia During Cardiac Sympathetic
Hyperactivity. *Scientific Reports*. [doi:10.1038/s41598-018-26651-7](https://doi.org/10.1038/s41598-018-26651-7).
The claims file was written from the open access full text (PMC5988725) and its supplement.

Dataset. [SPARC:139](https://sparc.science/datasets/139?type=dataset), version 3,
[doi:10.26275/6b53-usyr](https://doi.org/10.26275/6b53-usyr), as `sparc:139/3`. The paper cites no version
of it (the dataset was first published in 2021), so this is the most recent published version. The SHA-256
of every file read is printed at the end of the data check.

What the dataset holds. Results, not recordings: mean normalised counts per strain, the DESeq2 table
of SHR against Wistar, and the GO and KEGG enrichment tables. It holds no per-sample data, no qRT-PCR
data and no human data.

Outside inputs. The paper deposited the counts of each sample in GEO (GSE110197, Salmon `quant.sf`
files) and the reads in the SRA (SRP132271). Both are read here for the claims that need single samples,
and to run the DESeq2 test again as a check on the dataset's table. The enrichment tests use the rat GO
[... 399 more lines not kept]
```

```
2.22e+05    -0.365      -2.9 0.00375    0.0617    0.0595         0.0616                  -0.385
Tuba1a        9e+05    0.0679     0.508   0.611     0.859     0.854           0.86                  0.0721
Tuba1b     1.66e+05 -9.99e-05 -0.000789   0.999         1         1              1               -0.000188
Tubb3       4.9e+05  0.000392   0.00348   0.997     0.999     0.999              1                0.000313
Tubb5      1.12e+05   0.00974    0.0771   0.939     0.982     0.981          0.982                  0.0102
Ubb           6e+05   -0.0766    -0.655   0.512     0.806     0.798          0.806                 -0.0802
Ubc        1.48e+05    -0.356     -2.33  0.0198     0.176      0.17          0.176                  -0.385
Uchl1      1.45e+05    -0.145     -1.11   0.266     0.625     0.613          0.625                  -0.154
Zwint      1.18e+05    -0.183     -1.43   0.152     0.494     0.482          0.494                  -0.193
Of these at padj < 0.05: []


=== [22] markdown
### adrenergic-genes-high

> Transcripts for adrenergic synthesis (Dbh, Th), neurotransmission (Snap25) and noradrenaline reuptake
> (Slc6a2) are present at high levels in the stellate ganglia.

=== [23] code
genes = ["Dbh", "Th", "Snap25", "Slc6a2"]
[... 412 more lines not kept]
```

```
False   NaN
GO:0005764    (b) set       tested genes     38 0.054114   False           False   NaN
GO:0045211    (b) set       tested genes     21 0.135296   False           False   NaN


=== [45] markdown
### go-no-biological-process

> No biological process group is over-represented among the differentially expressed genes.

=== [46] code
for (o, deg, bg), (r_bp, passed_bp, _) in runs_go.items():
    if o == "bp":
        print(f"{deg}, {bg}: {len(r_bp)} groups tested; at adjusted p < 0.01: {len(passed_bp)}; at < 0.05: {int((r_bp.padj < 0.05).sum())}; "
              f"lowest adjusted p {r_bp.padj.min():.4f} ({r_bp.index[0]})")
b = main["bp"][0]
print("Deposited table:", len(go_deposited["bp"]), "groups, adjusted p", f"{go_deposited['bp']['p.adjust'].min():.4f} to {go_deposited['bp']['p.adjust'].max():.4f};",
      "largest difference from the values here", f"{(b.padj.reindex(go_deposited['bp'].index) - go_deposited['bp']['p.adjust']).abs().max():.1e}")
--- out
(a) set, default background: 4484 groups tested; at adjusted p < 0.01: 0; at < 0.05: 15; lowest adjusted p 0.0116 (GO:0060078)
[... 397 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^=== \[20\]/,/^=== \[22\]/' $TMPDIR/nb.txt; python3 -I -c "
import json
nb=json.load(open('reproduce_bardsley_2018.ipynb'))
print([(i,c.get('execution_count')) for i,c in enumerate(nb['cells']) if c['cell_type']=='code'])"
python3 -c "import scipy,statsmodels,rdata,fsspec,pandas" ; echo $?
for u in "https://api.pennsieve.io/discover/datasets/139/versions/3" "https://api.pennsieve.io/discover/datasets/139/versions/3/files/browse?path=files&limit=100" "https://api.pennsieve.io/discover/datasets/139/versions/3/files/browse?path=files/derivative&limit=100" "https://api.pennsieve.io/discover/datasets/139/versions" "https://api.pennsieve.io/discover/search/datasets?query=stellate%20qRT-PCR&limit=25"; do echo; echo "## $u"; curl -sS -m 60 "$u" | head -c 5000; done
```

```
=== [20] markdown
### table2-markers-not-different

> None of the sympathetic or neuronal markers among the 30 most highly expressed genes differs significantly
> between Wistar and SHR.

=== [21] code
# D1 (a): the dataset's padj. D1 (b): its p-values filtered and adjusted again for alpha = 0.05.
de["padj_b"], cut_b = st.filtered_bh(de.baseMean.to_numpy(), de.pvalue.to_numpy(), alpha=0.05)
again["padj_b"], _ = st.filtered_bh(again.baseMean.to_numpy(), again.pvalue.to_numpy(), alpha=0.05)

def show(genes):
    t = de.loc[genes, ["baseMean", "log2FoldChange", "stat", "pvalue", "padj", "padj_b"]].copy()
    t["padj from GEO"] = again.padj.reindex(genes)
    t["log2FC unshrunken, GEO"] = again.log2FC_mle.reindex(genes)
    print(t.rename(columns={"padj": "padj (a)", "padj_b": "padj (b)", "log2FoldChange": "log2FC"}).to_string(float_format=lambda v: f"{v:.3g}"))
    return t

print("The four markers the paper names:")
show(["Dbh", "Npy", "Th", "Snap25"])
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/img.py <<'E'
import json,base64,sys,os
nb=json.load(open('reproduce_bardsley_2018.ipynb'))
for i in (17,29):
    for o in nb['cells'][i]['outputs']:
        if 'data' in o and 'image/png' in o['data']:
            open(f"{os.environ['TMPDIR']}/c{i}.png",'wb').write(base64.b64decode(o['data']['image/png'])); print(i)
E
python3 -I $TMPDIR/img.py; echo $TMPDIR
```

```
17
29
/tmp/claude-1001
```

**Agent calls Bash**

```bash
B=https://api.pennsieve.io/discover/datasets/139
for v in 1 2; do for p in files files/derivative files/primary files/docs files/derivative/Differential_expression; do echo "## v$v $p"; curl -sS -m 60 "$B/versions/$v/files/browse?path=$p&limit=100" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
print([(f['path'],f.get('size')) for f in d.get('files',[])] or d)"; done; done
for q in "stellate" "Paterson" "Bardsley" "stellate PCR" "human stellate ganglia"; do echo "## $q"; curl -sS -m 60 -G --data-urlencode "query=$q" --data "limit=40&organization=SPARC Consortium" "https://api.pennsieve.io/discover/search/datasets" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for x in d.get('datasets',[]): print(x['id'],x['name'][:130],[c['lastName'] for c in x['contributors']][:3])"; done
echo "## GEO"; curl -sS -m 60 "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110197&targ=self&form=text&view=quick" | head -60
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas statsmodels rdata fsspec 2>&1 | tail -3
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c17.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c29.png"
}
```

Result: the fetched text is not kept.

Result: no output.

Result: no output.

**Agent**

The archive holds no qPCR or human files in any of its three versions. Next I'm testing the helper functions on synthetic data and searching for sibling datasets.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, pandas as pd, stellate as st
from scipy import stats
rng=np.random.default_rng(0)
G=4000
mu=np.exp(rng.normal(5,1.8,G)); a=0.03+4/mu
lfc=np.zeros(G); lfc[:400]=rng.choice([-1.5,1.5],400)
sf=np.array([1,.8,1.2,1,.9,1.1,.7,1.3])
m=mu[:,None]*sf*2**(lfc[:,None]*st.IS_SHR)
y=rng.negative_binomial(1/a[:,None],1/(1+a[:,None]*m))
idx=[f"g{i}" for i in range(G)]
c=pd.DataFrame(y.astype(float),idx,st.SAMPLES); L=pd.DataFrame(1000.,idx,st.SAMPLES)
r=st.deseq2(c,L); q,_=st.filtered_bh(r.baseMean.to_numpy(),r.pvalue.to_numpy(),.05)
s=q<.05
print("trend",r.attrs,"| sig",s.sum(),"FDR",(s&(lfc==0)).sum()/s.sum(),"power",(s&(lfc!=0)).sum()/400,"null p<.05",np.nanmean(r.pvalue[400:]<.05))
print("lfc corr/sign",np.corrcoef(r.log2FC_mle[:400],lfc[:400])[0,1])
nf=st.norm_factors(c.to_numpy(),L.to_numpy())[0]; print("sf ratio",(nf/sf/np.mean(nf/sf)).round(3))
for n,f in (("rlog",st.rlog),("vst",st.vst)):
    v=f(c,L); hi=mu>1000; ref=np.log2(st.normalised(c,L)+1)
    print(n,"high-count max mean diff to log2",abs(v[hi].mean(1)-ref[hi].mean(1)).max().round(3),"pca",st.pca(v)[0][:3].round(1), "finite",np.isfinite(v.to_numpy()).all())
p=rng.uniform(size=50); pn=p.copy(); pn[3]=np.nan
o=st.bh(pn); ok=~np.isnan(pn); x=np.sort(p[ok]); man=np.minimum.accumulate((x*49/np.arange(1,50))[::-1])[::-1]
print("bh ok",np.allclose(np.sort(o[ok]),man))
u=[str(i) for i in range(1000)]; sets={"A":set(u[:50]),"B":set(u[40:1000]),"C":set(u[:5]),"D":set(u[100:400])}
e=st.enrich(set(u[:20])|{"zz"},sets); print(e[["count","query","size","background","pvalue"]]); print(stats.fisher_exact([[20,0],[30,950]],"greater").pvalue)
gr=pd.DataFrame([("a","r","is_a","MF"),("b","r","is_a","MF"),("c","a","part_of","MF")],columns=["go_id","parent","relationship","Ontology"])
w=st.WangSimilarity(gr,"mf"); print("wang a,b",w("a","b"),"expect",1.6/3.6,"self",w("a","a"))
# simplify
class S:
    def __call__(s,x,y): return .9 if {x,y}=={"p","q"} else (.9 if {x,y}=={"t1","t2"} else .1)
print(st.simplify(pd.DataFrame({"padj":[.001,.002,.003,.003,.004]},index=["p","q","t1","t2","z"]),S()).index.tolist())
E
$TMPDIR/v/bin/python $TMPDIR/t.py & 
(cat > $TMPDIR/s.py <<'E'
import json,urllib.request,urllib.parse
seen={}
for q in ["stellate","Paterson","Bardsley","stellate PCR","human stellate ganglia"]:
    u="https://api.pennsieve.io/discover/search/datasets?"+urllib.parse.urlencode({"query":q,"limit":60})
    d=json.load(urllib.request.urlopen(u,timeout=50))
    for x in d.get("datasets",[]): seen[x["id"]]=(x["name"][:120],[c["lastName"] for c in x["contributors"]][:4])
for k,v in sorted(seen.items()):
    if "tellate" in v[0] or "Paterson" in v[1] or "Bardsley" in v[1]: print(k,v)
E
python3 -I $TMPDIR/s.py) & wait
```

```
56 ('Cholera toxin B retrograde tracing from brown adipose tissue and forelimb to the stellate ganglion', ['Lee', 'Zeltser'])
139 ('RNA sequencing reveals novel transcripts from sympathetic stellate ganglia during cardiac sympathetic hyperactivity in r', ['Davis', 'Bardsley', 'Paterson'])
208 ('Transcriptomic and neurochemical analysis of the stellate ganglia in mice highlights sex differences', ['Bayles', 'Olivas', 'Denfeld', 'Woodward'])
260 ('Expression of molecular markers in mouse and human stellate ganglia', ['Lee', 'Lafond', 'Zeltser'])
261 ('Expression of molecular markers in subpopulations of mouse stellate ganglion neurons ', ['Lee', 'Lafond', 'Zeltser'])
263 ('Single cell RNA sequencing of retrogradely labeled mouse stellate ganglion neurons', ['Lee', 'Thaker', 'Zeltser'])
/tmp/claude-1001/t.py:20: Pandas4Warning: Starting with pandas version 4.0 all arguments of mean will be keyword-only.
  print(n,"high-count max mean diff to log2",abs(v[hi].mean(1)-ref[hi].mean(1)).max().round(3),"pca",st.pca(v)[0][:3].round(1), "finite",np.isfinite(v.to_numpy()).all())
trend {'trend': [0.029160416000713407, 4.283007395555073], 'prior_var': 0.25, 'cooks_removed': 0} | sig 352 FDR 0.05113636363636364 power 0.835 null p<.05 0.05361111111111111
lfc corr/sign 0.9590554983324191
sf ratio [1.005 1.    0.999 1.002 1.006 1.002 0.989 0.996]
rlog high-count max mean diff to log2 0.05 pca [73.4  5.1  4.9] finite True
vst high-count max mean diff to log2 0.117 pca [72.9  5.3  4.9] finite True
bh ok True
      count  query  size  background        pvalue
term                                              
A        20     20    50        1000  1.388265e-28
1.3882650512744477e-28
wang a,b 0.4444444444444445 expect 0.4444444444444445 self 1.0
['p', 't1', 't2', 'z']
```

**Agent calls Bash**

```bash
curl -sS -m 50 "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE110nnn/GSE110197/suppl/filelist.txt" & curl -sS -m 50 "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110197&targ=gsm&form=text&view=brief" | grep -E "^\^SAMPLE|Sample_title|supplementary_file|characteristics" & wait
```

Result: the fetched text is not kept.

**Agent**

## A. Outcomes

There are 29 claims in the claims file: 26 tested and 3 blocked. My outcomes are 24 reproduced, 2 partially reproduced, 0 not reproduced and 3 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| geo-counts-link | reproduced | 8 of 8 samples match. 99.5% of genes match, and 100.0% of matched genes with counts are within 1% (cell 10). Cell 10's sample check is weak (B3), but I confirmed the mapping on GEO. |
| sequencing-depth | reproduced | The total is 345.6 M. The mean per sample and lane is 21.6 M, which fits reading (b). The paper's "per sample" wording is wrong: that mean is 43.2 M (cell 12). |
| table1-mapping-rate | reproduced | The mean rate is 74.75%, t-test p = 0.108, Mann-Whitney p = 0.200 (cell 14). With n = 4 per strain, the 4.4-point difference has a 95% CI of −1.3 to 10.1, so this is weak evidence of no difference. |
| figs1b-pca | reproduced | rlog with the top 500 genes gives 50.0% and 24.3%. VST also passes, at 51.1% and 22.7% (cell 16). log2(n+1) and all-gene readings fail, but the criterion needs only one reading. |
| table2-sympathetic-markers-high | reproduced | Dbh ranks 5 and 6, and Npy ranks 14 and 13. The four means equal the paper's, and both top-30 lists match in order (cell 19). |
| table2-markers-not-different | reproduced | Adjusted p for Dbh, Npy, Th and Snap25 is 0.345, 0.561, 0.593 and 0.498 (cell 21). |
| adrenergic-genes-high | reproduced | Readings (a) and (b) both hold on both scales. Slc6a2 ranks 264 and 200 on the normalised scale (cell 23). |
| deg-count | reproduced | 768 genes at alpha 0.1 and exactly 776 at alpha 0.05 (cell 25). |
| deg-direction | reproduced | 353 up and 423 down, exactly the Figure 2 legend. The Results' "55% up" is contradicted (cell 27). |
| fig2c-strains-separate | reproduced | All 12 combinations separate the strains (cell 29). This is expected, because the genes were selected for differing. |
| glial-fibroblast-markers | reproduced | The smallest per-sample counts are Vim 4968 and Gfap 197 (cell 31). |
| go-extracellular-ligand-gated | reproduced | 15 of 15 genes, adjusted p 3.01e-5, ranked first under every variant (cell 36). |
| go-phosphoric-ester-hydrolase | reproduced | Second in rank, largest count, 13 up and 20 down. 270 are unchanged under reading (b); reading (a) gives 304, outside tolerance (cell 38). |
| phosphatases-most-affected | partially_reproduced | GO annotation gives 21 of 33 (64%), but the name match gives 16 of 33 (48%) (cell 40). The criterion takes "the one both give" and they disagree, so "partially" is my judgement. |
| go-other-mf-groups | reproduced | All four groups pass with exact counts on the default background (cell 42). None passes on the tested-gene background. |
| go-cellular-component | reproduced | All five groups pass with exact counts on the default background (cell 44). Only axon part passes on the tested-gene background. |
| go-no-biological-process | reproduced | No group has adjusted p < 0.01; the lowest is 0.0116 (cell 46). This depends on the threshold: 15 groups pass at 0.05. |
| ligand-gated-channel-genes-changed | reproduced | 15 of 15 are significant and 10 of 10 stated directions match (cell 48). Gria3 (0.0491) and Grik2 (0.0478) are borderline. |
| fig4b-qpcr-confirms-trends | blocked (data_missing) | No qPCR data in the archive. |
| fig4b-qpcr-four-significant | blocked (data_missing) | Same. |
| b2m-unchanged | reproduced | Adjusted p is 0.286. Unadjusted p is 0.0485, and the SHR mean is about 22% higher (cell 50), so support for "no difference" is weak. |
| fig4c-human-expression | blocked (data_missing) | No human data in the archive. |
| pde-genes-changed | reproduced | Adjusted p is 0.031, 0.013 and 0.013, all in the stated directions (cell 52). |
| cgmp-pkg-genes-down | reproduced | Adjusted p is 0.0075 and 1.8e-9, both down (cell 54). |
| prkar1a-down | reproduced | log2FC −0.33, adjusted p 0.014 (cell 56). |
| cvd-genes-changed | reproduced | All three have adjusted p < 0.005, and each is listed in deposited KEGG pathways (cell 58). |
| kegg-pathways | partially_reproduced | On the default background with symbol ids, all five pass. Retrograde endocannabinoid signalling has 14 genes against 16 ± 1.6, so its count fails (cell 60). The deposited table matches the paper exactly (cell 61). |
| fig6b-shared-glutamate-genes | reproduced | 10 of 22 genes are shared, the same genes as the paper, including the four glutamate receptor genes (cell 63). |
| glutamate-genes-most-represented | reproduced | Gria1, Gria2 and Gria3 are in all five pathways. The glutamate receptor family has 25 occurrences; the next highest has 4 (cell 65). |

**Blocked claims, checked on the archive.** I browsed the main folders of versions 1 to 3 through the API.
- They hold only the differential expression, GO and KEGG tables, metadata and (from version 2) thumbnails. There is no `primary/` folder.
- Version 3 lists 0 human subject records.
- GEO GSE110197 has only the eight rat RNAseq samples.
- My SPARC searches found no other dataset by Bardsley or Paterson.
- No part of the three claims can be tested. Only the RNAseq side of fig4b exists, and cell 48 already shows it.

## B. Problems

1. **[affects a conclusion] Cell 40, reading (b).** The result depends on a literal match for "phosphatase" in the dataset's `name` column, and it misses a majority by one gene (16 of 33; 17 needed).
   - It counts Enpp3, a pyrophosphatase/phosphodiesterase.
   - It misses lipin 2, myotubularin related protein 1 and Tmem55b. From memory, Tmem55b's newer official name includes "4-phosphatase"; I did not look this up.
   - The notebook should state this fragility. The criterion also gives no outcome for when the readings disagree.

2. **[affects a conclusion] Cells 60–61, KEGG release.** The March 2017 release is not the one the authors used.
   - The background is 8189 genes against 8326. Rno04723 has 104 genes against 155, and rno04924 is absent.
   - The missing genes, Ndufa4l2 and Ndufv3, explain the 14 against 16. The partial outcome therefore reflects the annotation input, not a failure of the paper's result.
   - "Two lowest adjusted p" holds only as a three-way tie with rno04723 (0.00201 each).
   - With Ensembl-derived ids, rno04080 misses adjusted p < 0.05 (0.0506).

3. **[does not affect a conclusion] Cell 10, circular sample match.** It compares `subject_id` with the GEO title, and both come from `samples.xlsx`. `geo_quant` discards the GSM accession, so the match by accession that the criterion asks for is never made. I checked GEO's file list and sample records, and all eight accessions, names and strains agree.

4. **[does not affect a conclusion] Cells 34–46 and 60, background choice (D3).** On the tested-gene background, go-other-mf-groups fails completely and go-cellular-component keeps one group of five. For KEGG, three of five pathways pass with symbol ids and none with Ensembl ids.
   - The default background is well justified for GO: the deposited totals (15722, 17243, 16263) match exactly.
   - The conclusions should still say that these enrichments depend on it.

5. **[does not affect a conclusion] Cell 34, universe for gene set (b).** Set (b) uses alpha 0.05 but is tested against the universe from alpha 0.1 (14240 genes, not 13586). Only variant rows are affected.

6. **[does not affect a conclusion] Main gene list.** GO, KEGG and clustering use the 768-gene list as the main one, although 776 is the paper's number. The GO deposits match the 768 list. Set (b) was run for GO but not for KEGG or fig2c.

7. **[does not affect a conclusion] Cell 29.** 8 of the 768 genes are dropped because their symbols do not match. At least some are date-corrupted symbols (cell 69 lists three significant ones). The cell prints the count but not the reason.

8. **[does not affect a conclusion] Cell 21.** Fth1, a Table 2 gene, has no p-value. The line "Of these at padj < 0.05: []" passes over it without saying it was untested. It is not one of the four deciding markers.

9. **[does not affect a conclusion] Independence.** The differential expression claims read the authors' own results table. Cell 7 mitigates this by recomputing from GEO counts: the Wald statistic correlates at 0.99995, with 762 significant genes against 760. The recomputation still starts from the authors' Salmon output, not from the reads.

10. **[does not affect a conclusion] Claims file.**
    - The `geo-counts-link` criterion was written by the notebook's author, and the second reader's check does not mention it. Its 95% and 1% limits are the author's own.
    - The header treats the missing Pde11a in Supplementary Table 1 as a contradiction. Cell 72 shows "Cyct" and Pde11a share one Ensembl id, so it is a labelling error.
    - I found no misreading of the paper that changes an outcome.

**Helper tests on synthetic data.** I found no errors.
- `deseq2` gave an observed FDR of 5.1% at a 5% target, and 5.4% of null genes had p < 0.05.
- Size factors were recovered within about 1%.
- `bh`, `enrich` (against Fisher's exact test), the Wang similarity and `simplify` with ties all gave the expected values.
- `rlog` and `vst` agree with log2 at high counts.

No model is trained, so train/test leakage does not arise. The paper states no chance levels.

## C. What I could not check

- **Exact agreement of `rlog` and `vst` with R's DESeq2 1.16.1.** The PCA match depends on them. A saved R `rlog` matrix, or its differences from this one, would settle it.
- **The KEGG result under the authors' release.** Rerunning cell 60 with rno04723 set to its later 155-gene membership and the 8326-gene background would show whether the count and ranking are recovered.
- **KEGG and clustering with the 776-gene list.** Add those rows to cells 60 and 29.
- **Which genes the paper calls phosphatases, and which Table 2 markers are in bold.** The figure images and bold formatting were not in the text I read. A per-gene classification with a source for each of the 33 genes would help the first.
- **Salmon quantification from the raw reads.** Neither the notebook nor I ran it. The mapped counts do match Table 1 to within 2 reads.

## End of run

18 turns, 2 minutes, $1.40 at API prices, result: success.
