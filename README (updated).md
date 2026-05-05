# SDEV 2401 - Assignment 4 Create RESTful API with Django REST Framework

This assignment focuses on creating a RESTful API using Django REST Framework (DRF). You will implement user authentication, secure views, and create endpoints for managing data. This is going to be handy whenever you want to create a frontend application that consumes data from a backend API, or have another service consume your data from your application via an API.

For this assignment, we're going to build a Project management that allows users to register, log in, create projects, and manage tasks within those projects.

## Intructions

### Part 1: Implement Token authentication with a package and create registration and profile management endpoints

#### 0. Get your project ready.
- install requirements in a virtual environment named `venv`
- make and apply migrations.
- run the development server.

#### 1. Install `django-rest-framework`, `djoser` and  using pip in a virtual environment.
  - you can refer to the [django-rest-framework installation documentation here](https://www.django-rest-framework.org/#installation)
  - you can refer to the [djoser installation documentation here](https://djoser.readthedocs.io/en/latest/getting_started.html)

#### 2. Update `settings.py` to include the `INSTALLED_APPS` and configure REST framework and djoser settings.
 - Ensure that you include the `rest_framework.authtoken` in the  as well as we'll be using token authentication. You can refer to the class notes (as we've done this in class already), the [DRF documentation here](https://www.django-rest-framework.org/api-guide/authentication/#tokenauthentication) and the [djoser documentation here (same as above)](https://djoser.readthedocs.io/en/latest/getting_started.html).

#### 3. Configure the REST_FRAMEWORK settings in `settings.py` to use token authentication as the default authentication class.
```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
}
```

#### 4. Update the `urls.py` to include djoser URLs for authentication and user management.
 - The path `v1/auth/` should use `include('djoser.urls')` to add the djoser endpoints.
 - under the path `v1/auth/` you need to also include the basic token endpoints by adding `include('djoser.urls.authtoken')`.

Note: we did something very similar to this in class, so you can refer to the class notes as well.

#### 5. Create a superuser to test the authentication and user management endpoints.
```
python manage.py createsuperuser
```
Note: Remember these credentials for testing the login endpoint in Postman.
#### 6. Test the login with `Postman` with the following:
 - URL: `http://localhost:8000/v1/auth/token/login/`
 - Method: `POST`
 - Body (with the credentials): `raw` JSON
 ```json
 {
     "username": "your_username",
     "password": "your_password"
 }
 ```
 - You should receive a response with the authentication token, that looks like this:
 ```json
 {
     "auth_token": "your_generated_token"
 }
 ```

Remember to save these tokens for testing later.

#### 7. Test the if the token works by accessing a protected endpoint `http://localhost:8000/v1/auth/users/me/` with the `Authorization` header set to `Token your_generated_token` shown below:
- In postman, set the Headers tab with:
    - Key: `Authorization`
    - Value: `Token your_generated_token`
- URL: `http://localhost:8000/v1/auth/users/me/`
- Method: `GET`

- You should receive a response that looks like this

```
{
    "email": "dgmouris@gmail.com",
    "id": 1,
    "username": "dgmouris"
}
```

#### 8. Customize the user registration and profile management serializers to include the additional fields: 'role', 'full_name', and 'status' alongside existing needed fields such as 'username', 'email', and 'password'.
- Create custom serializers in `core/serializers.py` that extend the default djoser
    - import the following djoser serializers
    - `from djoser.serializers import UserCreateSerializer, UserSerializer`
    - Create a custom user creation serializer that extends `UserCreateSerializer` to include the additional fields. The fields needed should be as follows:
        - id
        - username
        - password
        - email
        - full_name
        - role
        - status
    - Create a custom user serializer that extends `UserSerializer` to include the additional fields. The fields needed should be as follows:
        - id
        - username
        - email
        - full_name
        - role
        - status
    - Note: we created something very similar to this in class, please refer to the class notes if needed.
- Configure djoser to use these custom serializers by updating the `DJOSER` settings in `settings.py`.
```python
DJOSER = {
    'USER_ID_FIELD': 'username',
    'USER_CREATE_PASSWORD_RETYPE': True,
    'SERIALIZERS': {
        'user_create': 'YOUR_USER_CREATE_SERIALIZER_PATH',
        'user': 'YOUR_USER_SERIALIZER_PATH',
        'current_user': 'YOUR_USER_SERIALIZER_PATH',
    },
}
```
#### 9. Test the user registration endpoint with Postman:
1. The first test is to register a new user with the following details:
    - URL: `http://localhost:8000/v1/auth/users/`
    - Method: `POST`
    - Body (raw JSON):
    ```json
    {
        "username": "new_user",
        "password": "samplepassword",
        "email": "new_user@test.com",
        "role": "developer",
        "full_name": "New User",
        "status": "active"
    }
    ```
    - You should receive a response with the created user's details, including the additional fields.
    - test the authentication token for the new user by logging in with the new user's credentials as shown in step 6.
    - Note you'll need to create another user with a different username with the role of 'project_manager' for testing in Part 2 the same way we've done here.

2. The second test is to get the new user's profile details using the token received from the login:
    - URL: `http://localhost:8000/v1/auth/users/me/`
    - Method: `GET`
    - Headers: `Authorization: Token your_new_user_generated_token`
    - You should receive a response with the new user's details, including the additional fields.

### Part 2: Management Command and Create the secure API views for the Project

Here we're going to create a management command to load initial data for projects and tasks, create serializers for the Project and Task models, and create API views to manage projects. We'll also secure the views so that only users with the 'project_manager' role can create new projects.

#### 1. Load finish the management command to load initial data for projects and tasks in `project_management/management/commands/load_part_2_data.py`.
- look at the code at `project_management/management/commands/load_part_2_data.py` and finish the project to add the variable `project3` and add the task for it (as shown in the comments).
    - `project3` should have the following details:
        - name: "CRM Migration"
        - description: "Migrate customer data to the new CRM system."
        - start_date: March 1, 2025
        - end_date: June 30, 2025
- Create the task for `project3` with the following details:
    - title: "Import data into CRM"
    - description: "Load the cleaned data into the new CRM system and verify integrity.- assigned_to: "Ian Thompson"
    - status: "Not Started"
    - due_date: May 1, 2025
- Run the management command to populate the database with initial data.
```
python manage.py load_part_2_data
```
This will give you all the projects and tasks needed for testing.

#### 2. Create serializers for Project and Task models in `project_management/serializers.py`

Use the `ModelSerializer` class from DRF to create the following serializers:
- `ProjectSerializer` for the `Project` model.
- `TaskSerializer` for the `Task` model (you'll use this in the next part)

Take a look [modelserializer docs link](https://www.django-rest-framework.org/api-guide/serializers/#modelserializer) for more information on how to do this.

We created something similar to this in class, so you can refer to the class notes if needed.

#### 3. Create the APIView for the `Project` with a `get` and `post` method in `project_management/views.py`
-  Import the models, serializers that you've created at the top of the file.
-  Import the permission class `IsProjectManager` that is provided for you in `core/permissions.py`.
    - Note: we created something similar to this in class, so you can refer to the class notes if needed.
-  Create a class class `ProjectAPIView` that extends `APIView` (already imported for you).
    - on the `get` method with the parameters `self`, `request`, and `pk=None`:
        - if there's a pk in the url, return that specific project.
            - get the project using `Project.objects.get(pk=pk)`.
            - serialize the project using `ProjectSerializer`.
            - return the serialized data with a 200 OK status.
        - if there's no pk, return all projects.
            - get all projects using `Project.objects.all()`.
            - serialize the projects using `ProjectSerializer` with `many=True`.
            - return the serialized data with a 200 OK status.
    - on the `post` method with the parameters `self` and `request`:
        - create a new project using the data from the request.
            - serialize the data using `ProjectSerializer`.
            - if the data is valid, save the project and return the serialized data with a 201 Created status.
            - if the data is not valid, return the errors with a 400 Bad Request status.
    - use the `get_permissions` method to set the permissions:
        - if the request method is `POST`, use the `IsProjectManager` permission class.
        - for other methods, use the `IsAuthenticated` permission class.

#### 4. Add the urls for the ProjectAPIView in `project_management/urls.py`
- Import the `ProjectAPIView` at the top of the file.
- Add two new paths for the `ProjectAPIView`:
    - path `projects/` for the list of projects (GET) and creating a new project (POST).
        - use the `as_view()` method to create the view.
        - use the name `project-list-create` for this path.
    - path `projects/<int:pk>/` for retrieving a specific project (GET).
        - use the `as_view()` method to create the view.
        - use the name `project-detail` for this path.

#### 5. Add the urls in the project `assignment_4_project/urls.py` with path `v1/api/` to include the app urls.

#### 6. Test the Project API endpoints with Postman:
IMPORTANT: Note make sure that you've registers a new user with the 'project_manager' role using the registration endpoint from Part 1, and log in to get the authentication token for that user for the POST request test.

- Test the GET all projects endpoint:
    - URL: `http://localhost:8000/v1/api/projects/`
    - Method: `GET`
    - Headers: `Authorization: Token your_generated_token`
        - Note: the token should be for any authenticated user.

- Test the GET specific project endpoint:
    - URL: `http://localhost:8000/v1/api/projects/1/`
    - Method: `GET`
    - Headers: `Authorization: Token your_generated_token`
        - Note: the token should be for any authenticated user.

- Test the POST create project endpoint (only for project managers):
    - URL: `http://localhost:8000/v1/api/projects/`
    - Method: `POST`
    - Headers: `Authorization: Token your_project_manager_token`
        - Note: the token should be for a user with the 'project_manager' role.
    - Body (raw JSON):
    ```json
    {
        "name": "New Project",
        "description": "Description of the new project.",
        "start_date": "2025-01-01",
        "end_date": "2025-12-31"
    }
    ```

### Part 3: The shortcut, creating a ModelViewSet for Task model

Here we're going to use the ModelViewSet class from DRF to create the API endpoints for the Task model. This will automatically provide the standard actions (list, create, retrieve, update, partial_update, destroy) without needing to define each method manually.

#### 1. Create a ModelViewSet for the `Task` model in `core/views.py`.
- Import the `viewsets` module from `rest_framework` at the top of the file (already done for you).
- Create a class `TaskViewSet` that extends `viewsets.ModelViewSet`.
    - set the `queryset` attribute to `Task.objects.all()`.
    - set the `serializer_class` attribute to `TaskSerializer`.
    - set the `permission_classes` attribute to `[IsAuthenticated]` to allow only authenticated users to access the endpoints.

Note you'll probably need the [modelviewset docs link](https://www.django-rest-framework.org/api-guide/viewsets/#modelviewset) and class examples for reference.

#### 2. Add the URL routing for the `TaskViewSet` in `project_management/urls.py`.
To set up URL routing for the API endpoints using Django REST Framework's router, and add it to the project. We've done this in class, so you can refer to the class notes if needed.
    - Create a router instance using the `DefaultRouter` class from `rest_framework.routers` imported for you.
    - Register the `TaskViewSet` with the router using the prefix `tasks` and the basename `task`.
        [url routing docs link](https://www.django-rest-framework.org/api-guide/routers/)
    - Include the router URLs in the `urlpatterns` list using the `include()` function.

#### 3. Test the Task API endpoints with Postman:
- Test the GET all tasks endpoint:
    - URL: `http://localhost:8000/v1/api/tasks/`
    - Method: `GET`
    - Headers: `Authorization: Token your_generated_token`
        - Note: the token should be for any authenticated user.

- Test the GET specific task endpoint:
    - URL: `http://localhost:8000/v1/api/tasks/1/`
    - Method: `GET`
    - Headers: `Authorization: Token your_generated_token`
        - Note: the token should be for any authenticated user.

- If those two above work then you can skip the POST and PATCH tests since ModelViewSet provides those automatically.

Note: we did something very similar to this in class, so you know you can refer to the class notes if needed.


## Desired Output

### Part 1: Desired output (shown in Postman)
1. Using postman logging in with the superuser credentials to get the auth token:
(using superuser dgmouris with a password samplepassword, your will be different)
![logging in with admin](./images/part_1_login_with_admin_get_token.gif)

2. Using postman to register a new user, logging in, and seeing the additional fields
The first request is a post request to create a new user.
The second request is a post request to login with the new user's credentials to get the auth token.
The third request is a get request to get the new user's details using the auth token.
![register new user and login](./images/part_1_register_new_user_and_login.gif)


### Part 2: Desired output (shown in Postman)
1. Using postman to login as a project manager and get the auth token, list all project, and then get a specific project.
![project manager get projects](./images/part_2_project_manager_get_projects.gif)
Note: this shows how the detail should work with different projects and what happens
when a project is not found.

2. Using Postman to create a new project as a project manager
![project manager create project](./images/part_2_project_manager_create_project.gif)

3. Using Postman to create a new project as a developer (should fail)
![developer create project fail](./images/part_2_developer_create_project_fail.gif)

### Part 3: Desired output (shown in Postman)

1. Logging in as any authenticated user and getting all tasks and a specific task.
![get tasks as authenticated user](./images/part_3_get_tasks_as_authenticated_user.gif)

## Extra Challenges (optional)

### Add a model for Comments on tasks.

Create a model called `Comment` that allows users to add comments to tasks. Each comment should be associated with a specific task and user, and should include a timestamp of when the comment was created. Implement API endpoints to create, retrieve, update, and delete comments. Ensure that only the user who created a comment can edit or delete it.

### Add an endpoint to list all tasks for a specific project.

Create an API endpoint `api/v1/project/<id>/tasks` that allows users to retrieve all tasks associated with a specific project. The endpoint should accept a project ID as a parameter and return a list of tasks for that project. Ensure that only authenticated users can access this endpoint.

### Add a frontend in React or another framework of your choice.

This is a more open-ended challenge. Create a simple React frontend that interacts with the API you created in this assignment. The frontend should allow users to register, log in, view projects and tasks, and manage tasks according to their roles.

### Add filtering and searching capabilities to the Task API.

Enhance the Task API to support filtering and searching. Implement query parameters that allow users to filter tasks based on status (e.g., completed, pending) and search for tasks by title or description. Ensure that the filtering and searching functionality is efficient and works seamlessly with the existing API endpoints.

## Rubric

### 10 points - Part 1:  Customize user model, Implement Token authentication with a package and create registration and profile management endpoints

| Level                | Feedback Description                                                                        |
| -------------------- | ------------------------------------------------------------------------------------------- |
| Excellent            | API Endpoints work and Code behaves like desired output, code is formatted correctly, and uses correct techniques. |
| Satisfactory         | API Endpoints work and Code behaves like desired output but code formatted incorrectly.                            |
| Incomplete/Incorrect | API Endpoints somewhat work and Code does not behave like desired ouput but the program works somewhat.                     |
| Poor                 | API Endpoints somewhat work and Code does not behave like desired ouput, program does not use best practices.               |
| Missing              | Broken/Missing/Way Off                                                                      |


### 10 points - Part 2: Management Command,  Create the API views and secure them


| Level                | Feedback Description                                                                        |
| -------------------- | ------------------------------------------------------------------------------------------- |
| Excellent            | API Endpoints work and Code behaves like desired output, code is formatted correctly, and uses correct techniques. |
| Satisfactory         | API Endpoints work and Code behaves like desired output but code formatted incorrectly.                            |
| Incomplete/Incorrect | API Endpoints somewhat work and Code does not behave like desired ouput but the program works somewhat.                     |
| Poor                 | API Endpoints somewhat work and Code does not behave like desired ouput, program does not use best practices.               |
| Missing              | Broken/Missing/Way Off                                                                      |


### 10 points - Part 3: The shortcut, creating a ModelViewSet for Task model


| Level                | Feedback Description                                                                        |
| -------------------- | ------------------------------------------------------------------------------------------- |
| Excellent            | API Endpoints work and Code behaves like desired output, code is formatted correctly, and uses correct techniques. |
| Satisfactory         | API Endpoints work and Code behaves like desired output but code formatted incorrectly.                            |
| Incomplete/Incorrect | API Endpoints somewhat work and Code does not behave like desired ouput but the program works somewhat.                     |
| Poor                 | API Endpoints somewhat work and Code does not behave like desired ouput, program does not use best practices.               |
| Missing              | Broken/Missing/Way Off                                                                      |

## Academic Integrity Note.

You must demonstrate incremental development of your solution. This means that you must begin work on your solution as soon as possible and commit often to the assignment repository. Each commit must demonstrate functional improvements to the solution. Failure to show incremental work during the assignment period will result in loss of marks of up to 20%.

Additionally, you are encouraged to use external resources to help you learn what is needed for the assignment. However, if you submit code that differs greatly from what was demonstrated in class it must be documented (e.g. comments, citations, etc.) and you may be asked to provide a verbal explanation of how the code works to your instructor. Failure to explain any code you submitted will be considered as potential evidence of academic misconduct and may trigger an investigation, potentially resulting in further consequences.
