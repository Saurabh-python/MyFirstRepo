import requests

session =requests.Session()

session.cookies.update({'my_second_cookie':'2nd Cookie'})
response = session.get('https://httpbin.org/cookies',
                        cookies={'my_first_cookie':'1st Cookie'},)

print(response.status_code)
print(response.text)
