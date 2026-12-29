import sqlite3
import requests
import json
connection=sqlite3.connect("github.db")
cursor=connection.cursor()
#create a table to store github repository analyser data
cursor.execute("""CREATE TABLE IF NOT EXISTS repository(username  TEXT NOT NULL PRIMARY KEY,repository_list TEXT NOT NULL,total_repositories INTEGER NOT NULL,total_stars INTEGER NOT NULL,largest_repository TEXT NOT NULL,least_repository TEXT NOT NULL,most_stared_repository TEXT NOT NULL,least_stared_repository TEXT NOT NULL,largest_star_size_ratio TEXT NOT NULL,lowest_star_size_ratio TEXT NOT NULL)""")       
def insertdata(repos,user_name):
    #create a dictionary to store the star-size ratio with its name
       repository_list=[] 
       rating_ratio={}
#to store the stars counts with its repository name
       repository_stars_dict={}
#to store the size with its repository name
       repository_size_dict={}
       total_repositories=0
       total_stars=0
       for repo in repos: 
             repository_list.append(repo["name"])
             if repo["name"]:
                 total_repositories+=1
             total_stars+=repo["stargazers_count"]
       cursor.execute(f"""DROP TABLE IF EXISTS "{user_name}" """)
       cursor.execute("""DELETE FROM repository WHERE username=?""",(user_name,))
       cursor.execute(f"""CREATE TABLE IF NOT EXISTS "{user_name}" (repository_name TEXT NOT NULL,size INTEGER NOT NULL,stars INTEGER NOT NULL,star_size_ratio REAL NOT NULL ,language TEXT NOT NULL)""")
       for repo in repos:
            repo_name=repo["name"]
            size=repo["size"]
 #store repository size with name as dictionary
            repository_size_dict[repo_name]=size
            stars=repo["stargazers_count"]
#store star_count with repository name as dictionary
            repository_stars_dict[repo_name]=stars
            if size==0:
                star_size_ratio=0
            else:
                star_size_ratio=stars/size
#store star_size_ratio with the repository name
            rating_ratio[repo_name]=star_size_ratio
            language = repo["language"] or "Unknown"
            cursor.execute(f"""INSERT INTO "{user_name}"(repository_name,size,stars,star_size_ratio,language)  VALUES(?,?,?,?,?)""",(repo_name,size,stars,star_size_ratio,language))
       maximum_stars=max(repository_stars_dict,key=repository_stars_dict.get)
       minimum_stars=min(repository_stars_dict,key=repository_stars_dict.get)  
       maximum_size=max(repository_size_dict,key=repository_size_dict.get)
       minimum_size=min(repository_size_dict,key=repository_size_dict.get)
       largest_repo=f"{maximum_size} :{repository_size_dict[maximum_size]} KB"
       smallest_repo=f"{minimum_size} :{repository_size_dict[minimum_size]} KB"
       most_stared_repo=f"{maximum_stars} :{repository_stars_dict[maximum_stars]} star"
       least_stared_repo=f"{minimum_stars} :{repository_stars_dict[minimum_stars]} star"
       maximum_star_size_ratio=max(rating_ratio,key=rating_ratio.get)
       minimum_star_size_ratio=min(rating_ratio,key=rating_ratio.get)
       largest_star_size_ratio_repo=f"{maximum_star_size_ratio}:{rating_ratio[maximum_star_size_ratio]}"
       least_star_size_ratio_repo=f"{minimum_star_size_ratio}:{rating_ratio[minimum_star_size_ratio]}"
       repository_list=json.dumps(repository_list)
       cursor.execute("""INSERT INTO repository(username ,repository_list,total_repositories,total_stars,largest_repository,least_repository,most_stared_repository,least_stared_repository,largest_star_size_ratio,lowest_star_size_ratio)    VALUES(?,?,?,?,?,?,?,?,?,?) """,(user_name,repository_list,total_repositories,total_stars,largest_repo,smallest_repo,most_stared_repo,least_stared_repo,largest_star_size_ratio_repo,least_star_size_ratio_repo))
       connection.commit()
def getdata(user_name):
    user_name=str(user_name)
    repository_data=cursor.execute(f"""SELECT repository_name,size,stars,star_size_ratio,language FROM "{user_name}" """).fetchall()
    repository_list=cursor.execute(f"""SELECT repository_list FROM repository WHERE username=?""",(user_name,)).fetchone()
    repository_list = json.loads(repository_list[0])
    total_repositories=cursor.execute(f"""SELECT total_repositories FROM repository WHERE username=?""",(user_name,)).fetchone()[0]
    total_stars=cursor.execute(f"""SELECT total_stars FROM repository WHERE username=?""",(user_name,)).fetchone()[0]
    largest_repository=cursor.execute(f"""SELECT largest_repository FROM repository WHERE username=?""",(user_name,)).fetchone()[0]
    least_repository=cursor.execute(f"""SELECT least_repository FROM repository WHERE username=?""",(user_name,)).fetchone()[0]
    most_stared_repository=cursor.execute(f"""SELECT most_stared_repository FROM repository WHERE username=?""",(user_name,)).fetchone()[0]
    least_stared_repository=cursor.execute(f"""SELECT least_stared_repository FROM repository WHERE username=?""",(user_name,)).fetchone()[0]
    largest_star_size_ratio=cursor.execute(f"""SELECT largest_star_size_ratio FROM repository WHERE username=?""",(user_name,)).fetchone()[0]
    lowest_star_size_ratio=cursor.execute(f"""SELECT lowest_star_size_ratio FROM repository WHERE username=?""",(user_name,)).fetchone()[0]
    return repository_data,repository_list,total_repositories,total_stars,largest_repository,least_repository,most_stared_repository,least_stared_repository,largest_star_size_ratio,lowest_star_size_ratio
def display_user(repository_data,repository_list,total_repositories,total_stars,largest_repository,least_repository,most_stared_repository,least_stared_repository,largest_star_size_ratio,lowest_star_size_ratio):
    print("==REPOSITORY DETAILS==")
    if len(repository_list)==0:
      print("no repository found in this GitHub profile ")
    else:
#show repository name, language, star,size
      for repo in repository_data:
        print("Name:", repo[0])
        print("Size:",repo[1],"KB")
        print("Stars:", repo[2])
        print("Star_size_ratio:",repo[3])
        print("Language:", repo[4])
        repo_lower=repo[0].lower()
        repository_list.append(repo_lower)
        print("-"*25)
#github summary
      print("====GITHUB SUMMARY REPORT====")
#show the total number of repository 
      print("Total repositories:",total_repositories)
#show total stars or rating of the profile 
      print("Total stars:",total_stars)
#show all the largest size repository 
      print("Largest repository:",largest_repository)
#show all the smallest size repository
      print("Least repository:",least_repository)
#show all the most stared repository 
      print("Most-stared repository:",most_stared_repository)
#show all the lowest stared repository 
      print("Least-stared repository:",least_stared_repository)
#find the maximum star-size ratio
      print(f"Largest star-size ratio:",largest_star_size_ratio)
#show all the smallest star-size ratio repository 
      print(f"Lowest star-size ratio:",lowest_star_size_ratio)
      print("==FILTER REPOSITORY==")
      while True:         
          repo_name=input("Enter the repository name:").strip()
          if repo_name.lower()=="exit":
            break
          elif repo_name.lower() in repository_list:
           for repo in repository_data:
             if repo_name.lower()==repo[0].lower():
                print("Name:", repo[0])
                print("Size:",repo[1],"KB")
                print("Stars:", repo[2])
                print("Star_size_ratio:",repo[3])
                print("Language:", repo[4])
                repo_lower=repo[0].lower()
                repository_list.append(repo_lower)
                print("-"*25)
          else:
              print("repository not found.") 

#guthub repository analyser
print("==WELLCOME TO GITHUB REPOSITORY ANALYSER==")
print("ENTER-1-SEE SAVED USER")
print("ENTER-2-SEARCH USER")
print("ENTER-3-EXIT")
while True:
 try:
  choice=int(input("Enter your choice:"))
  if choice ==1:
    database_username_list=[]
    print("=SAVED USERNAME=")
    database_username=cursor.execute("""SELECT username FROM repository""").fetchall()
    count=1
    for row in database_username:
        print(f"{count}.{row[0]}")
        count+=1
        database_username_list.append(row[0])   
    print("ENTER-exit-EXIT")
    while True: 
      user_name = input("Enter the GitHub username:").strip()
      if user_name.lower()=="exit":
        break
      elif user_name in database_username_list:
        data = getdata(user_name)
        if data[2]==0:
            print("No repositories found in this account")
        else:
            display_user(*data)
      else:
        print("please,enter correct username")
  elif choice==2:
   print("=SEARCH USER=")
#take userinput
   user_name = input("Enter the GitHub username:").strip()
#github url
   url = f"https://api.github.com/users/{user_name}/repos"
#handle error
   try:
    all_repos = []

    page=1
    while True:
      response = requests.get(
          url,
          params={"per_page": 10, "page": page},
          timeout=10
      )
      response.raise_for_status()

      repos = response.json()
      if not repos:
        break
      else:  
        all_repos.extend(repos)
        page+=1

    repos = all_repos
    if not repos:
        print("No repositories found in this account")
        cursor.execute(f"""DROP TABLE IF EXISTS "{user_name}" """)
        cursor.execute("""DELETE FROM repository WHERE username=?""",(user_name,))
    # Create the user's empty table
        cursor.execute(f"""CREATE TABLE IF NOT EXISTS "{user_name}"(repository_name TEXT NOT NULL,size INTEGER NOT NULL,stars INTEGER NOT NULL,star_size_ratio REAL NOT NULL,language TEXT NOT NULL)""")
# Save the account in the main table
        cursor.execute("""INSERT INTO repository VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""", (user_name,json.dumps([]),0,0,"N/A","N/A","N/A","N/A","N/A","N/A"))

        connection.commit()
    else:
       insertdata(repos,user_name)
       data = getdata(user_name)
       display_user(*data)
 #handle http error
   except requests.exceptions.Timeout:
    print("Request Timed out.please try again.")
   except requests.exceptions.HTTPError as e:
    if response.status_code==404:
      print("GitHub username not found.")
    else:
      print("Httprror:", e)
#handle requestexception error
   except requests.exceptions.RequestException as e:
    print("Request failed:", e)
  elif choice==3:
      print("=THANKS=")
      connection.close()
      break
      
  else:
    print("invalid choice")
 except ValueError:
     print("Enter number among 1,2,3. ")
