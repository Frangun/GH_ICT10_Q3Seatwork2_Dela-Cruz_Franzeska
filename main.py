from pyscript import document, display

    # ELIGIBILITY

def teams(e):
    document.getElementById("output1").innerHTML = ""
    document.getElementById("output").innerHTML = ""
    registration = document.querySelector('input[name="registration"]:checked').value
    clearance = document.querySelector('input[name="clearance"]:checked').value
    grade = document.getElementById("grade").value
    section = document.getElementById("section").value

    if registration == "yes" and clearance == "yes" and grade in ["7", "8", "9", "10"]:
        eligible = "Yes"
    else:
        eligible = "You are not eligible for registration."

    eligibility = eligible

    if eligibility == "Yes" and section in ["ruby"]:
        team="Red Team"
    elif eligibility == "Yes" and section in ["sapphire"]:
        team="Blue Team"
    elif eligibility == "Yes" and section in ["emerald"]:
        team="Green Team"
    elif eligibility == "Yes" and section in ["topaz"]:
        team="Yellow Team"
    elif eligibility == "You are not eligible for registration.":
        team="none"

    # TEAMS & IMG

    if team == "Red Team":
        display(f'You are part of the Red Bulldogs!', target='output')
        document.getElementById("output1").innerHTML = "<img src='r.jpeg' alt='Red Team' height='40%' width='40%'>"
    elif team == "Blue Team":
        display(f'You are part of the Blue bears!', target='output')
        document.getElementById("output1").innerHTML = "<img src='b.jpg' alt='Blue Team' height='40%' width='40%'>"
    elif team == "Green Team":
        display(f'You are part of the green hornets!', target='output')
        document.getElementById("output1").innerHTML = "<img src='g.jpeg' alt='Green Team' height='40%' width='40%'>"  
    elif team == "Yellow Team":
        display(f'You are part of the Yellow Tigers!', target='output')
        document.getElementById("output1").innerHTML = "<img src='y.jpeg' alt='Yellow Team' height='40%' width='40%'>"
    elif team == "none":
        display(f'Sorry, but you are not registered.', target='output')

        