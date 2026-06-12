from django.shortcuts import render,redirect
from django.contrib import messages
from .models import franchise
from .models import agent_registration
from .models import franchise_verification
from .models import adminlogin
from .models import franchiselogin
from .models import agentlogin
from .models import generation_Form
from .models import franchiseadd_agent
from django.db.models import Q
# Create your views here.



def agentregister(request):
    if request.method=='POST':
        register=agent_registration()
        register.username=request.POST['agentName']
        register.contact_no=request.POST['contactNo']
        register.email=request.POST['email']
        register.city=request.POST['city']
        register.address=request.POST['address']
        register.profile_picture=request.FILES['profilePic']
        register.aadhar_picture=request.FILES['aadharPic']
        register.bank_name=request.POST['bankName']
        register.ifsc_Code=request.POST['ifscCode']
        register.account_number=request.POST['accountNo']
        register.passbook_print=request.FILES['passbookPrint']
        register.save()
    return render(request,'agent_registration.html')

def franchiserequest(request):
    print(request.session)
    if 'username' in request.session:
        print(request.session['username'])
        frequest=franchise.objects.all()
        return render(request,'franchies_request.html',{'frequest':frequest})
    else:
        #print(request.session['username'])
        return render(request,'admin_login.html')

def viewfranchise(request,id):
    frequest=franchise.objects.get(id=id)
    print(frequest.payment_status)
    if frequest.payment_status == 'pending':
        return render(request,'view_more_franchis_request.html',{'frequest':frequest})
    elif frequest.payment_status == 'accept':
        ver=franchise_verification.objects.get(person_id=id)
        return render(request,'view_more_franchis_request.html',{'ver':ver})
    else:
        return render('franchise_request')
    
def fransverification(request):
    if request.method=='POST':
        id=request.POST['id']
        fran=franchise.objects.get(id=id)
        verify=franchise_verification()
        verify.registration_fee=request.POST['amount']
        verify.transaction_number=request.POST['transactionmode']
        verify.mode_of_payment=request.POST['payment_mode']
        verify.date_of_register=request.POST['registerdate']
        verify.person_id=request.POST['franchiseid']
        fran.payment_status='accept'
        fran.approval_status='accept'
        verify.category='franchise'
        fran.save()
        verify.save()   
    return render(request,'view_more_franchis_request.html')

def agentrequest(request):
    agent=agent_registration.objects.all()
    return render(request,'agent_request.html',{'agent':agent})

def viewagent(request):
    if request.method=='POST':
        id=request.POST['id']
        agent=agent_registration.objects.get(id=id)
        return render(request,'agent_request',{'agent':agent})
    return redirect('agent_html')

def admin_log(request):
    if request.method=='POST':
        adlog=adminlogin()
        adlog.username=request.POST['username']
        adlog.password=request.POST['password']
        check_ad=adminlogin.objects.get()
        if check_ad:
            request.session['username']=check_ad.username
            request.session['password']=check_ad.password
            return render(request,'admin_dashboard.html')
        else:
            messages.success(request,"invalid credentials")
    return render(request,'admin_login.html')

def admindashboard(request):
    if 'username' in request.session:
        print('present')
    else:
        return redirect('admin_log')

def logout(request):
    request.session.flush()
    return render(request,'admin_login.html')


def franchisedashboard(request):
    if 'username' in request.session:
        print('present')
    else:
        return redirect('franchise_log')
    return render(request,"franches_dashboard.html")
   
def franslogout(request):
    request.session.flush()
    return render(request,'franches_login.html')

def agentdashboard(request):
    if 'username' in request.session:
        print('present')
    else:
        return redirect('agent_log')
    return render(request,"agent_dashboard.html")

def agentlogout(request):
    request.session.flush()
    return render(request,'agent_login.html')

def franchiseviewprofile(request):
    if 'username' in request.session:
        #user=request.session['username']
        frequest=franchise.objects.get(username=request.session['username'])
        return render(request,'franchise_view_profile.html',{'frequest':frequest})
    else:
        return redirect('franchise_log')
    
def manageprofile(request):
    if 'username' in request.session:
        register=agent_registration.objects.get(username=request.session['username'])
        return render(request,'agent_manage_profile.html',{'register':register})
    else:
        return redirect('agent_log')

def edit(request,id):
    register=agent_registration.objects.get(id=id)
    return render(request,"agent_update.html",{'register':register})

def insert(request):
    if request.method=='POST':
        id=request.POST['id']
        regis=agent_registration.objects.get(id=id)
        regis.username=request.POST['agentName']
        regis.contact_no=request.POST['contactNo']
        regis.email=request.POST['email']
        regis.address=request.POST['address']
        regis.bank_name=request.POST['bankName']
        regis.ifsc_Code=request.POST['ifscCode']
        regis.account_number=request.POST['accountNo']
        regis.save()
    return render(request,'agent_manage_profile.html')
     
def franchiseupdate(request,id):
    frequest=franchise.objects.get(id=id)
    return render(request,'franchise_update.html',{'verify':frequest})

def franchiseinsert(request):
    if request.method=='POST':
        id=request.POST['id']
        franupd=franchise.objects.get(id=id)
        franupd.franchise_name=request.POST['franchiseName']
        print(request.POST['franchiseName'])
        franupd.started_from=request.POST['startedFrom']
        franupd.city=request.POST['city']
        franupd.state=request.POST['state']
        franupd.address1=request.POST['address']
        franupd.username=request.POST['agentName']
        franupd.contact_no=request.POST['contactNo']
        franupd.email=request.POST['email']
        franupd.city=request.POST['city']
        franupd.address2=request.POST['partnerAddress']
        franupd.bank_name=request.POST['bankName']
        franupd.ifsc_code=request.POST['ifscCode']
        franupd.account_number=request.POST['accountNo']
        franupd.save()
    return render(request,'franchise_view_profile.html')


def franchise_log(request):
    if request.method=='POST':
        username=request.POST['agentName']
        password=request.POST['password']
        check_frans=franchise.objects.filter(Q(username=username,password=password)).first()
        if check_frans:
            request.session['agentName']=check_frans.username
            request.session['password']=check_frans.password
            return render(request,'franches_dashboard.html')     
        else:
            messages.success(request,"invalid credentials")   
    return render(request,'franches_login.html')

def addfranchise(request):
    if request.method=='POST':
        fran=franchise()
        print(request.POST['franchiseName'])
        fran.franchise_name=request.POST['franchiseName']
        fran.started_from=request.POST['startedFrom']
        fran.city=request.POST['city']
        fran.state=request.POST['state']
        fran.address1=request.POST['address']
        fran.franchise_store=request.FILES['franchiseStore']
        fran.username=request.POST['agentName']
        fran.password=request.post['password']
        fran.contact_no=request.POST['contactNo']
        fran.email=request.POST['email']
        fran.city=request.POST['partnerCity']
        fran.address2=request.POST['partnerAddress']
        fran.profile_picture=request.FILES['profilePic']
        fran.aadhar_picture=request.FILES['aadharPic']
        fran.bank_name=request.POST['bankName']
        fran.ifsc_code=request.POST['ifscCode']
        fran.account_number=request.POST['accountNo']
        fran.passbook_print=request.FILES['passbookPrint']
        fran.save()
    return render(request,'add_frenches.html')


def agent_log(request):
    if request.method=='POST':
        #agentlog=agentlogin()
        username=request.POST['username']
        password=request.POST['password']
        check_agent=franchiseadd_agent.objects.filter(Q(username=username,password=password)).first()
        if check_agent:
            request.session['username']=check_agent.username
            request.session['password']=check_agent.password
            return render(request,'agent_dashboard.html')     
        else:
            messages.success(request,"invalid credentials")   
    return render(request,'agent_login.html')

def addagent(request):
    if 'agentName' in request.session:
        franchiseone=franchise.objects.get(username=request.session['agentName'])
        #print(request.session['username'])
    if request.method=='POST':
        fransaddagent=franchiseadd_agent()
        fransaddagent.franchise_id=request.POST['Franchise_id']
        fransaddagent.username=request.POST['agentName']
        fransaddagent.password=request.POST['password']
        fransaddagent.contact_no=request.POST['contactNo']
        fransaddagent.email=request.POST['email']
        fransaddagent.city=request.POST['city']
        fransaddagent.address=request.POST['address']
        fransaddagent.profile_pictures=request.FILES['profilePic']
        fransaddagent.aadhar_pictures=request.FILES['aadharPic']
        fransaddagent.bank_name=request.POST['bankName']
        fransaddagent.ifsc_code=request.POST['ifscCode']
        fransaddagent.account_number=request.POST['accountNo']
        fransaddagent.passbook_print=request.FILES['passbookPrint']
        fransaddagent.save()    
        return render(request,'add_agent.html')
    return render(request,'add_agent.html',{'franchiseone':franchiseone})


def generationleads(request,):
    if 'username' in request.session:
        frachis=franchiseadd_agent.objects.get(username=request.session['username'])
        fransresult=franchiseadd_agent.objects.get(username=request.session['username'])
        print(request.session['username'])
    if request.method=='POST':
        leads=generation_Form()
        leads.franchise_id=request.POST['franchise_id']
        leads.agent_id=request.POST['agent_id']
        leads.name=request.POST['name']
        leads.email=request.POST['email']
        leads.contact_number=request.POST['contact']
        leads.City=request.POST['city']
        leads.State=request.POST['state']
        leads.Service=request.POST['service']
        leads.Description=request.POST['description']
        leads.save()
        return render(request,'lead_form.html')
    return render(request,'lead_form.html',{'fransresult':fransresult,'frachis':frachis})

def franchiseviewlead(request):
    if 'agentName' in request.session:
        print(request.session['agentName'])
        frequest=franchise.objects.get(username=request.session['agentName'])
        print(frequest.id)
        franchiseaddagent = franchiseadd_agent.objects.filter(
            franchise_id=str(frequest.id)
        )
        genleads=generation_Form.objects.filter(Q(franchise_id=frequest.id))
        fransres=franchiseadd_agent.objects.all()
        return render(request,'franchise_view_lead.html',{'frequest':frequest,'genleads':genleads,'fransres':fransres,'franchiseaddagent':franchiseaddagent})
    








