import nox


# 5.2 is LTS, end of life April 2028
@nox.session(python=["3.11", "3.12", "3.13", "3.14"])
def test520(session):
    session.install("django>=5.2,<5.3")
    session.run("python", "load_tests.py")


# 6.1 end of life December 2027
@nox.session(python=["3.12", "3.13", "3.14", "3.15"])
def test610(session):
    session.install("django>=6.1,<6.2")
    session.run("python", "load_tests.py")
