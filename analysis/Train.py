import sklearn
from sklearn import preprocessing #数据预处理“https://blog.csdn.net/weixin_40807247/article/details/82793220”
from sklearn.preprocessing import LabelEncoder #编码转换
from sklearn.preprocessing import StandardScaler#归一化处理 “https://blog.csdn.net/wzyaiwl/article/details/90549391”
from sklearn.model_selection import StratifiedShuffleSplit #分层抽样功能 “https://blog.csdn.net/wtzhu_13/article/details/93903868”
from sklearn.ensemble import RandomForestClassifier #随机森林
from sklearn.svm import SVC,LinearSVC #支持向量机
from sklearn.linear_model import LogisticRegression #逻辑回归
from sklearn.neighbors import KNeighborsClassifier #KNN算法
from sklearn.naive_bayes import GaussianNB #朴素贝叶斯
from sklearn.tree import DecisionTreeClassifier #决策树分类器
from sklearn.ensemble import AdaBoostClassifier
from sklearn.ensemble import GradientBoostingClassifier#梯度提升

from sklearn.metrics import classification_report,precision_score,recall_score,f1_score
from sklearn.metrics import confusion_matrix #混淆矩阵
from sklearn.metrics import make_scorer #从性能指标或损失函数中创建一个记分标准
from sklearn.ensemble import VotingClassifier #集成学习

from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score #轮廓系数

import statsmodels.api as sm #详情介绍：Introduction - statsmodels

X=user_value
y=user_value_data["Response"].values

spl = StratifiedShuffleSplit(n_splits=5,test_size=0.2,random_state=0)
print(spl)
print("训练数据集和测试数据集被分成的组数：",spl.get_n_splits(X,y))

#目标y值
user_value_data["Response"].values

#建立训练数据集和测试数据集
for train_index,test_index in spl.split(X,y):
    print("train:",train_index,"test:",test_index)
    X_train,X_test=X.iloc[train_index],X.iloc[test_index]
    y_train,y_test=y[train_index],y[test_index]
    
    #输出数据集大小
print("原始数据集特征：",X.shape,
     "训练数据集特征：",X_train.shape,
      "测试数据集特征：",X_test.shape)
print("原始数据标签：",y.shape,
     "训练数据标签：",y_train.shape,
     "测试数据标签：",y_test.shape)

#选择机器学习算法
#使用分类算法，这里选择8种分类算法
Classifiers =[
    ["Random Forest",RandomForestClassifier()],
    ["Support Vector Machine",SVC()],
    ["LogisticRegression",LogisticRegression()],
    ["KNN",KNeighborsClassifier()],
    ["Naive Bayes",GaussianNB()],
    ["Decision Tree",DecisionTreeClassifier()],
    ["AdaBoostClassifier",AdaBoostClassifier()],
    ["GradientBoostingClassifier",GradientBoostingClassifier()],
]


#训练模型
Classify_result=[]
names=[]
prediction=[]
for name,classifier in Classifiers:
    classifier =classifier
    classifier.fit(X_train,y_train)
    y_pred=classifier.predict(X_test)
    recall = recall_score(y_test,y_pred)
    precision = precision_score(y_test,y_pred)
    f1=f1_score(y_test,y_pred)
    class_eva = pd.DataFrame([recall,precision,f1])
    Classify_result.append(class_eva)
    name=pd.Series(name)
    names.append(name)
    y_pred=pd.Series(y_pred)
    prediction.append(y_pred)
    
    #评估模型
"""recall召回率：原本为对的当中，预测为对的比例（值越大越好，1为理想状态）
   precision精确率：预测为对的当中，原本为对的比例（值越大越好，1为理想状态）

   F1-Score F1分数：指标综合了Precision和recall的产出结果
   F1-Score取值范围0-1，1代表模型输出的结果最好，0代表模型输出结果最差
"""
names = pd.DataFrame(names)
names=names[0].tolist()
# names
result = pd.concat(Classify_result,axis=1)
result.columns =names
result.index=["recall","precision","F1score"]
result

