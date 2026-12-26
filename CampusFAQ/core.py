"""Grounded retrieval with TF-IDF and a low-confidence refusal."""
import json
from dataclasses import dataclass
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def parse_kb(raw):
    data=json.loads(raw)
    if not isinstance(data,list) or not 2<=len(data)<=500:
        raise ValueError("Knowledge base must contain 2–500 FAQ entries.")
    ids=set()
    for item in data:
        if not isinstance(item,dict):
            raise ValueError("Each FAQ must be an object.")
        for name in ("id","question","answer"):
            if not isinstance(item.get(name),str) or not item[name].strip() or len(item[name])>4000:
                raise ValueError(f"Invalid {name} field.")
        if item["id"] in ids:
            raise ValueError("Duplicate FAQ ID.")
        ids.add(item["id"])
        aliases=item.get("aliases",[])
        if not isinstance(aliases,list) or len(aliases)>50 or not all(isinstance(x,str) and len(x)<=300 for x in aliases):
            raise ValueError("Invalid FAQ aliases.")
    return data

@dataclass(frozen=True)
class Answer:
    text: str
    question: str | None
    score: float
    suggestions: tuple[str,...]

class FAQIndex:
    def __init__(self, knowledge):
        self.knowledge=knowledge
        docs=[]
        self.owners=[]
        for i, item in enumerate(knowledge):
            for phrase in [item["question"], *item.get("aliases",[])]:
                docs.append(phrase)
                self.owners.append(i)
        self.words=TfidfVectorizer(ngram_range=(1,2),stop_words="english")
        self.chars=TfidfVectorizer(analyzer="char_wb",ngram_range=(3,5))
        self.word_vectors=self.words.fit_transform(docs)
        self.char_vectors=self.chars.fit_transform(docs)

    def ask(self,query,threshold=.22):
        query=query.strip()
        if not query or len(query)>1000:
            raise ValueError("Enter a question between 1 and 1,000 characters.")
        ws=cosine_similarity(self.words.transform([query]),self.word_vectors)[0]
        cs=cosine_similarity(self.chars.transform([query]),self.char_vectors)[0]
        scores=[0.0]*len(self.knowledge)
        for owner,w,c in zip(self.owners,ws,cs):
            scores[owner]=max(scores[owner],float(.65*w+.35*c))
        ranked=sorted(range(len(scores)),key=lambda x:scores[x],reverse=True)
        top=ranked[0]
        picks=tuple(self.knowledge[i]["question"] for i in ranked[:3] if scores[i]>.05)
        if scores[top]<threshold:
            return Answer("I couldn't confidently match that question. Please consult the official office or try a different question.",None,scores[top],picks)
        item=self.knowledge[top]
        return Answer(item["answer"],item["question"],scores[top],picks[1:])

def default_kb():
    return parse_kb(Path(__file__).with_name("knowledge.json").read_text(encoding="utf-8"))
