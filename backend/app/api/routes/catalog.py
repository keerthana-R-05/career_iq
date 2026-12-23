from fastapi import APIRouter
from urllib.parse import quote_plus
router = APIRouter(prefix="/api/catalog", tags=["Jobs and Learning"])
ROLE_JOBS={
 'python developer':[('Junior Python Developer',['Python','Flask','SQL']),('Python Backend Developer',['Python','REST API','SQL']),('Python Developer Intern',['Python','Data structures'])],
 'java developer':[('Junior Java Developer',['Java','OOP','SQL']),('Java Backend Developer',['Java','Spring','REST API']),('Java Developer Intern',['Java','Data structures'])],
 'frontend developer':[('Junior Frontend Developer',['HTML','CSS','JavaScript']),('React Developer',['React','JavaScript','CSS']),('Frontend Developer Intern',['HTML','CSS','React'])],
 'data analyst':[('Junior Data Analyst',['SQL','Python','Pandas']),('Business Data Analyst',['Excel','SQL','Data visualisation']),('Data Analyst Intern',['Excel','SQL','Python'])],
 'qa automation engineer':[('QA Automation Engineer',['Selenium','Testing','Java/Python']),('Junior QA Engineer',['Manual testing','API testing']),('Automation Tester Intern',['Selenium','Python'])]
}
@router.get('/jobs')
def jobs(role:str='', skills:str=''):
 key=role.lower()
 rows=next((v for k,v in ROLE_JOBS.items() if k in key),[])
 terms=[x.strip() for x in skills.split(',') if x.strip()]
 items=[]
 for title,required in rows:
  matching=[s for s in required if any(s.lower() in t.lower() or t.lower() in s.lower() for t in terms)]
  query=quote_plus(title+' entry level')
  items.append({'id':title.lower().replace(' ','-'),'title':title,'company':'External job search','location':'Based on the job platform filters','type':'Role-matched search','skills':required,'matching_skills':matching,'match_count':len(matching),'search_url':f'https://www.linkedin.com/jobs/search/?keywords={query}'})
 items.sort(key=lambda x:x['match_count'],reverse=True)
 return {'live':False,'notice':'These are role-matched job searches, not individually verified vacancies. Open the job platform to view current listings.','items':items}
@router.get('/courses')
def courses():
 return {'live':False,'notice':'Curated public learning links; not a live course catalogue.','items':[
 {'title':'Python Tutorial','provider':'Python.org','url':'https://docs.python.org/3/tutorial/'},
 {'title':'SQLBolt','provider':'SQLBolt','url':'https://sqlbolt.com/'},
 {'title':'React Learn','provider':'React','url':'https://react.dev/learn'},
 {'title':'MDN JavaScript Guide','provider':'MDN','url':'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide'},
 {'title':'Pandas Getting Started','provider':'Pandas','url':'https://pandas.pydata.org/docs/getting_started/index.html'},
 {'title':'Selenium Documentation','provider':'Selenium','url':'https://www.selenium.dev/documentation/'}]}
