import json
import boto3

def lambda_handler(event, context):
    tag_value='stage-email'
    if event['function']=="list":
            
        region1 = event['region']
        #tag_value=event['tag']
        running_instances = []
        ec2client = boto3.client('ec2',region_name=region1)
        response = ec2client.describe_instances()
        for reservation in response["Reservations"]:
            for instance in reservation["Instances"]:
                if instance['State']['Name'] == 'terminated':
                    continue
               
               
                instance_id = instance["InstanceId"]
                y = "unnamed"
                if 'Tags' in instance:
                    
                    for tag in instance['Tags']:
                        if tag["Value"]==tag_value:
                            x = instance["InstanceId"]
                            for ntag in instance["Tags"]:
                                if ntag['Key'] == "Name":
                                    y = ntag["Value"]
                            running_instances.append({"id":x,"name":y})
           
           
        returnString = "List of instances having the tag *" + tag_value + "* are: \n\n"
        for i in running_instances:
            returnString = returnString + "\n" + i["id"] + " *" +  i["name"] + "*"
                
        return(returnString)
        
    elif event['function']=='list_running':
        region1 = event['region']
        #tag_value=event['tag']
        running_instances = []
        ec2client = boto3.client('ec2',region_name=region1)
        response = ec2client.describe_instances()
        for reservation in response["Reservations"]:
            for instance in reservation["Instances"]:
                if instance['State']['Name'] == 'terminated':
                    continue
                
                instance_id = instance["InstanceId"]
                #print(instance_id)
                #print(instance['Tags'])
                y = "unnamed"
                if 'Tags' in instance:
                    
                    for tag in instance['Tags']: 
                    #print(tag)
                        if tag["Value"]==tag_value:
                            if instance['State']['Name'] == 'running':
                                x = instance["InstanceId"]
                                for ntag in instance["Tags"]:
                                    if ntag['Key'] == "Name":
                                        y = ntag["Value"]
                                running_instances.append({"id":x,"name":y})
           
    #ec2client.start_instances(InstanceIds=running_instances)
    
        if len(running_instances)==0:
            returnString = "There are no instances running \n\n"
        else:
            returnString = "List of running instances having the tag *" + tag_value + "* are: \n\n"
            for i in running_instances:
                returnString = returnString + "\n" + i["id"] + " *" +  i["name"] + "*"
                    
        return (returnString)
        
        
    elif event['function']=='start_all':
        region1 = event['region']
        #tag_value=event['tag']
        running_instances = []
        running_instances_names = []
        ec2client = boto3.client('ec2',region_name=region1)
        response = ec2client.describe_instances()
        for reservation in response["Reservations"]:
            for instance in reservation["Instances"]:
                if instance['State']['Name'] == 'terminated':
                    continue
                
                instance_id = instance["InstanceId"]
                y = "unnamed"
                if 'Tags' in instance:
                    
                    for tag in instance['Tags']:
                        if tag["Value"]==tag_value:
                            x = instance["InstanceId"]
                            for ntag in instance["Tags"]:
                                if ntag['Key'] == "Name":
                                    y = ntag["Value"]
                            running_instances.append(x)
                            running_instances_names.append(y)
           
           
        ec2client.start_instances(InstanceIds=running_instances)
        
        
        returnString = "Started all the instances having the tag *" + tag_value + "*: \n\n"
        for i in range(len(running_instances)):
            returnString = returnString + "\n" + running_instances[i] + " *" +  running_instances_names[i] + "*"
                
        return(returnString)
        
        
    elif event['function']=='stop_all':
        region1 = event['region']
        #tag_value=event['tag']
        running_instances = []
        running_instances_names = []
        ec2client = boto3.client('ec2',region_name=region1)
        response = ec2client.describe_instances()
        for reservation in response["Reservations"]:
            for instance in reservation["Instances"]:
                if instance['State']['Name'] == 'terminated':
                    continue
                
                instance_id = instance["InstanceId"]
                y = "unnamed"
                for tag in instance['Tags']:
                    if tag["Value"]==tag_value:
                        x = instance["InstanceId"]
                        for ntag in instance["Tags"]:
                            if ntag['Key'] == "Name":
                                y = ntag["Value"]
                        running_instances.append(x)
                        running_instances_names.append(y)
           
           
        ec2client.stop_instances(InstanceIds=running_instances)
        
        returnString = "Following instances having the tag *" + tag_value + "* are now stopped: \n\n"
        for i in range(len(running_instances)):
            returnString = returnString + "\n" + running_instances[i] + " *" +  running_instances_names[i] + "*"
                
        return(returnString)
        
   
    elif event['function']=='start':
        region1 = event['region']
        instances = event['instances']
        running_instances = []
        ec2 = boto3.client('ec2', region_name=region1)
        for instance in instances:
            
            ec2client = boto3.client('ec2',region_name=region1)
            response = ec2client.describe_instances(InstanceIds=[instance])
            for reservation in response["Reservations"]:
                for instance in reservation["Instances"]:
                    y = "unnamed"
                    if 'Tags' in instance:
                        
                        for tag in instance['Tags']:  
                            
                            if tag['Value'] == tag_value:    
                                for ntag in instance["Tags"]:
                                    if ntag['Key'] == "Name":
                                        y = ntag["Value"]
                                running_instances.append(y)
                                if instance['State']['Name'] == 'running':
 
                                    returnString = "One or more of the given instances is already running. Please check again. \n\n"
    
                                    return (returnString)
    

                                ec2.start_instances(InstanceIds=instances)
                            
        returnString = "Following instances are now started having tag  *" + tag_value + "* : \n\n"
        for i in range(len(instances)):
            returnString = returnString + "\n" + instances[i] + " *" +  running_instances[i] + "*"
                
        return(returnString)
        
        
    elif event['function']=='stop':
        region1 = event['region']
        instances=event['instances']
        running_instances = []
        ec2 = boto3.client('ec2', region_name=region1)
        for instance in instances:
            
            ec2client = boto3.client('ec2',region_name=region1)
            response = ec2client.describe_instances(InstanceIds=[instance])
            for reservation in response["Reservations"]:
                for instance in reservation["Instances"]:
                    y = "unnamed"
                    if 'Tags' in instance:
                        
                        for tag in instance['Tags']:
                            if tag['Value'] == tag_value: 
                                for ntag in instance["Tags"]:
                                    if ntag['Key'] == "Name":
                                        y = ntag["Value"]
                                running_instances.append(y)
                                if instance['State']['Name'] == 'stopped':
 
                                    returnString = "One of more of the given instances are already stopped \n\n"
    
                                    return (returnString)
        

                                ec2.stop_instances(InstanceIds=instances)
                            
                            
        returnString = "Following instances are now stopped :" 
        for i in range(len(instances)):
            returnString = returnString + "\n" + instances[i] + " *" +  running_instances[i] + "*"
                
        return(returnString)
        
        
        
    else:
        returnString = "please check the syntax and try again: \n\n "
        returnString = returnString +  ' \n'.join([str(elem) for elem in instances])
        return (returnString)
