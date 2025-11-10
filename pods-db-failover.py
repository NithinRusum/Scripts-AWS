import boto3
import json
import socket
import os
import time
import requests

# Create a Route 53 client
route53_client = boto3.client('route53')
slack_webhook_url = "https://hooks.slack.com/services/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"
# Specify the hosted zone ID for your domain

hosted_zone_id = os.environ['hostedZoneId']
# Specify the domain name you want to retrieve the IP address for

domain_name = os.environ['domainName']

secondary_node_ip = os.environ['secondaryNodeIp']

primary_node_ip = os.environ['primaryNodeIp']


def lambda_handler(event, context):
    
# Call the list_resource_record_sets method to retrieve DNS records for the domain
    ip_from_route53 ='x'
    ip_address= ""
    response = route53_client.list_resource_record_sets(
        HostedZoneId=hosted_zone_id,
        StartRecordName=domain_name,
        StartRecordType='A',  # You can change this to 'AAAA' for IPv6 records
        MaxItems='1'  # Limit to 1 record to get the IP address
    )
    
    #print(response)
# Extract the IP address from the response
    if 'ResourceRecordSets' in response:
        for record_set in response['ResourceRecordSets']:
            #print(record_set)
            if record_set['Name'] == domain_name and record_set['Type'] == 'A':
                ip_address = record_set['ResourceRecords'][0]['Value']
                print(f"The IP address of {domain_name} is {ip_address}")
                break
    
    print(ip_address)
    if ip_address == primary_node_ip:
        ip_from_route53 = 'primary'

    else:
        ip_from_route53 = 'secondary'
    
    print(ip_from_route53)
    
    if node_is_unhealthy(primary_node_ip) and node_is_unhealthy(secondary_node_ip):
        print("all instances down")
        return {
        'statusCode': 200,
        'body': 'ALL INSTANCES DOWN',
    }
    
    if ip_from_route53 == 'primary':
        
        if node_is_unhealthy(primary_node_ip,sleep=True):
            
            r53_response = change_pointing(secondary_node_ip)
            flag1 = 'secondary'

            web_hook_link = slack_webhook_url
            headers = {
            'Content-Type': 'application/json',
              }
            #data = json.dumps({"name": response})
            string1 = "Pods DB Domain is now pointing to " + flag1
            data1={'text': string1}
            response3 = requests.post(web_hook_link, headers=headers, data=json.dumps(data1))
            print (response3)
            print(response)
    
    else:
        if node_is_unhealthy(secondary_node_ip,sleep=True):
            r53_response = change_pointing(primary_node_ip)
            flag1 = 'primary'

            web_hook_link = slack_webhook_url
            headers = {
                'Content-Type': 'application/json',
                }
            #data = json.dumps({"name": response})
            string1 = "Pods DB Domain is now pointing to " + flag1
            data1={'text': string1}
            response3 = requests.post(web_hook_link, headers=headers, data=json.dumps(data1))
            print (response3)

    return {
        'statusCode': 200,
        'body': 'Traffic diverted',
    }




def node_is_unhealthy(node_ip,sleep=False):
    max_consecutive_failures = 3
    consecutive_failures= 0
    
    #while consecutive_failures < max_consecutive_failures:
    for consecutive_failure in range(max_consecutive_failures): 
        try:
            # Attempt to establish a TCP connection to the primary node on port 5672
            socket.create_connection((node_ip, 5672), 3)
            # Reset consecutive failures if the connection succeeds
            #consecutive_failures = 0
            break  # Exit the loop on successful connection
        except (ConnectionError,TimeoutError):
            consecutive_failures += 1
        if sleep:
            time.sleep(15)
            print(consecutive_failure, "failed checks")

            
    
    return consecutive_failures >= max_consecutive_failures



def change_pointing(ip_address):
    response1 =''
    response1 = route53_client.change_resource_record_sets(
                    HostedZoneId=hosted_zone_id,
                    ChangeBatch={
                        'Changes': [
                                {
                        'Action': 'UPSERT',
                        'ResourceRecordSet': {
                        'Name': domain_name,
                        'Type': 'A',  # Change to 'AAAA' for IPv6 records
                        'TTL': 30,  # Time to Live in seconds
                        'ResourceRecords': [
                            {
                                'Value': ip_address
                            }
                        ]
                    }
                }
        ]
    }
)