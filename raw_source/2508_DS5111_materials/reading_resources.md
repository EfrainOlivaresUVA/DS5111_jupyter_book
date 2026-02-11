# General reading resources for the course
The following are the reading resources for the labs.
* Some of the reading is marked `required`.
    - The quizzes may often referred to material from this section.
    - Some of this material is good to read and try out stuff at the command line.
* Reading not marked `required`
    - Should be skimmed.  Approach it as if you were looking at a book in a bookstore and thinking... "what is this book about, what make good reference sections"
    - This material will come in handy when doing the labs and are good resources to help you get the most of the tools you'll play with.
* Some material is also indicated for those that want to go further.
    - These texts can get more involved, take a peek.  If it piques your interest feel free to ask about it at office hours.
    - or... incorporate concepts in these readings and let me know so I can consider that for final grading.



# 1 Linux Command Line and Makefiles:
* [The Linux Command Line][LinuxCommandLine], Chapters 1-5 Assigned at a SKIM (looking through the chapters in a 'would I buy this book' level first, then as a resource) LEVEL
* [Mastering Python For Bioinformatics][PythonBiofio] Appendix A (REQUIRED reading, and note that is  ONLY Appendix A)

[LinuxCommandLine]: https://learning.oreilly.com/library/view/the-linux-command/9781492071235/
[PythonBioinfo]: https://learning.oreilly.com/library/view/mastering-python-for/9781098100872/app01.html#idm45666223879840



# 2 Testing with pytest
There are several python test tools, but I've yet to find one that is as flexible and useful as pytest.  Some of you may use unittest which comes with python, but for the labs let's use pytest so you can add this to your toolset.

* Read through and get the ideas from chapters 1-6 of [Python Testing With Pytest, Second Edition](https://learning.oreilly.com/library/view/python-testing-with/9781680509427/)
* You don't need to turn in the exercises from the reading. Reserve execution of pytest to apply them to YOUR code as we add it to our repo.  I'll request some specific points at our lectures, and you should be able to then add tests and run them in make/github-actions.
4. Note: As you read, pay particular attention to the **features** the tool provides.  Testing is something you execute.  "Testing" or designing tests is something you **do**, more like painting or playing a musical instrument.  You kind of need to know the concepts, know your instruments, experience it, AND THEN execute in real time when you're programming.  We'll cover the concepts in class.  The instrument in this case is pytest.  And you'll execute on your code as you write the labs.
  
Here's some particular points to stop and notice along the way.

- [Chapter 2 Structure Test Functions](<https://learning.oreilly.com/library/view/python-testing-with/9781680509427/f_0026.xhtml#structure>)- Please **NOTE** that you should strive to have all your tests have a `Given/When/Then` header.  It will make it much easier to give you feedback during code review.

- [Chapter 2 Running a Subset of Tests](<https://learning.oreilly.com/library/view/python-testing-with/9781680509427/f_0028.xhtml#subset>)- We usually use all these methods, but pay particular attention to the **\-k** flag.

- [Chapter 6 Markers](<https://learning.oreilly.com/library/view/python-testing-with/9781680509427/f_0064.xhtml>)- Markers are a great feature of the pytest tool.  At their core, they are python 'decorators', something we'll cover in class for a deeper understanding, but you don't need to know the internals to get familar with them in pytest.
  
- [Chapter 5 Parametrization](<https://learning.oreilly.com/library/view/python-testing-with/9781680509427/f_0057.xhtml#param_func>)- Actually, you may skim the first few pages, what we're really interested in here is the example `ch5/test_func_param.py`. Take note of how the `@pytest.mark.parametrize` decorator is used. If you only look at the example and can pick up what to do from there, that is good enough.

# 3 CI/CD Github Actions Reading Assignment
Required since this tool, (sub-tool of github), is widely used and given our reliance on git/github, is a great tool to have as a resource.

## Book: [Learning Github Actions, Brent Laster](https://learning.oreilly.com/library/view/learning-github-actions/9781098131067/)

Required: Chapters 2, 3, and Chapter 4, up to and including 'Committing the Initial Workflow'.

That's roughly 45ish pages in the printed book.  Note that you should 'read to understand' chapters 2 and 3.
When you get to chapter 4, zoom in your focus since that will be directly hands-on applicable to this weeks lab.

* For reference: [Link to the online github actions documentation](https://docs.github.com/en/actions)


# 4 Virtual Envirnments, and creating a package Reading 
Required
## Book: [Dead Symple Python, Jason McDonald](https://learning.oreilly.com/library/view/dead-simple-python/9781098156671/c02.xhtml#h1-500920c02-0003)
* Chapter 2 from **Packages and Virtual Environments** pg 18 to 36 (18 pages)
* Chapter 4 from **The Python Module Search Path** to end of chapter (3 pages only)


# 5 Design Patterns Reading Assignment
Required reading.  Design Patterns are the logical next step past scripting/programming/coding and I do believe it will give you a new way to look at code.
## Book: [Mastering Python Design Patterns - Second Edition](<https://learning.oreilly.com/library/view/mastering-python-design/9781788837484/>)
    - Preface
    - The Factory Pattern
    - Singleton

* A good reference to see patterns in a different language: [Design Patterns in Ruby Chapter 3. Varying the Algorithm with the Template Method](<https://learning.oreilly.com/library/view/design-patterns-in/9780321490452/ch03.html>)

# 6 Databases

## Book: [Beginning Database Design Solutions](<https://learning.oreilly.com/library/view/beginning-database-design/9780470385494/>)

Optional since we covered some of this in class:
- Ch1 Goals of Effective DB Design 
- Ch2 Database Types


**Main reading:**
I would recommend
| Chapter | Chapter Title                           | Sections   | Focus                                               |
| --      | --                                      | --         | --                                                  |
| 3       | Relational DB Fundamentals              | 3.1 - 3.8  | Read for understanding                              |
| 4       | Understanding User Needs                | 4.1 - 4.17 | Soft skill: Skim, then refer back while doing lab   |
| 5       | Translating User Needs into Data Models | 5.1 - 5.6  | Soft skill: Skim, then refer back while doing lab   |
| 7       | Normalizing Data                        | 7.1 - 7.12 | Hard skill: Understand it, practice during your lab |





# 7 DBT (Data Build Tool)
I've not found a good book on DBT yet.  So we'll approach it by reviewing the documentation and working with it live.  We'll have a chance to add our data to DBT and then connect onto an Snowflake instance to get some experience.

* [DBT Documentation Page](https://www.getdbt.com/lp/dbt-the-data-build-tool?utm_medium=paid-search&utm_source=google&utm_campaign=q2-2024_us-nonbrand-database-design_co&utm_content=_kw-datatool-ph___&utm_term=all_na_us&cq_cmp=20033614019&utm_term=databuild%20tool&utm_campaign=us-nonbrand-database-design_co&utm_source=adwords&utm_medium=ppc&hsa_acc=8253637521&hsa_cam=20033614019&hsa_grp=150039236302&hsa_ad=729606574208&hsa_src=g&hsa_tgt=kwd-1928637286011&hsa_kw=databuild%20tool&hsa_mt=p&hsa_net=adwords&hsa_ver=3&gad_source=1&gclid=Cj0KCQiA4-y8BhC3ARIsAHmjC_HOrqpkFHnpVt7JbGZL240Tm1qmkTGlXPRDKaSbwUxdwoUx10Vw3RAaAkkiEALw_wcB)

# 8 Snowflake 
This section is required since this tool is so ubiquitous and is not freely available.  So we want to make the most of our use in the class.
## Book: [Snowflake Essentials](<https://learning.oreilly.com/library/view/snowflake-essentials-getting/9781484273166/>)
- Chapter 3 Snowflake Data Cloud Architecture
- Chapter 4 Snowflake Web Interface: Classic Console
- Chapter 8 Database Objects
- Chapter 9 Querying and Cloning Data In Snowflake
- Chapter 11 Semi-structured Data in Snowflake
- Chapter 12 Loading Data

# 9 Python Reading Resources

## Book: [Modern Python Library](https://learning.oreilly.com/library/view/modern-python-standard/9781788830829/)
* [Counting Frequencies](https://learning.oreilly.com/library/view/modern-python-standard/9781788830829/00759777-ccb8-4558-890b-0f1d50599761.xhtml)
* [Clean Up Text](https://learning.oreilly.com/library/view/modern-python-standard/9781788830829/3f3c6c4d-9be0-4c2b-b1a4-f87ca9374f22.xhtml)
* [Logging To File](https://learning.oreilly.com/library/view/modern-python-standard/9781788830829/cf238f15-dcc2-48ed-ac1d-81c36fe9e2c3.xhtml)







