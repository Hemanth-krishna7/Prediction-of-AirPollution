from django.urls import path
from django.contrib import admin
from Remote_User import views as remoteuser
from prediction_of_air_pollution import settings
from Service_Provider import views as serviceprovider
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', remoteuser.login, name="login"),
    path('Register1/', remoteuser.Register1, name="Register1"),
    path('Predict_AirPollution/', remoteuser.Predict_AirPollution, name="Predict_AirPollution"),
    path('ViewYourProfile/', remoteuser.ViewYourProfile, name="ViewYourProfile"),
    path('serviceproviderlogin/', serviceprovider.serviceproviderlogin, name="serviceproviderlogin"),
    path('View_Remote_Users/', serviceprovider.View_Remote_Users, name="View_Remote_Users"),
    path('charts/<str:chart_type>', serviceprovider.charts, name="charts"),
    path('charts1/<str:chart_type>', serviceprovider.charts1, name="charts1"),
    path('likeschart/<str:like_chart>', serviceprovider.likeschart, name="likeschart"),
    path('Find_Air_Pollution_Predicted_Ratio/', serviceprovider.Find_Air_Pollution_Predicted_Ratio, name="Find_Air_Pollution_Predicted_Ratio"),
    path('View_Air_Pollution_Predicted_Details/', serviceprovider.View_Air_Pollution_Predicted_Details, name="View_Air_Pollution_Predicted_Details"),
    path('Train_Test_Datasets/', serviceprovider.Train_Test_Datasets, name="Train_Test_Datasets"),
    path('Download_Trained_DataSets/', serviceprovider.Download_Trained_DataSets, name="Download_Trained_DataSets"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)