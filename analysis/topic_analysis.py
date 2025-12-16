import sklearn
from sklearn import preprocessing #数据预处理
from sklearn.preprocessing import LabelEncoder #编码转换
from sklearn.preprocessing import StandardScaler#归一化处理 
from sklearn.model_selection import StratifiedShuffleSplit #分层抽样功能
from sklearn.ensemble import RandomForestClassifier #随机森林
from sklearn.svm import SVC,LinearSVC #支持向量机
from sklearn.linear_model import LogisticRegression #逻辑回归
from sklearn.neighbors import KNeighborsClassifier #KNN算法
from sklearn.naive_bayes import GaussianNB #朴素贝叶斯
from sklearn.tree import DecisionTreeClassifier #决策树分类器
from sklearn.ensemble import AdaBoostClassifier
from sklearn.ensemble import GradientBoostingClassifier#梯度提升

from sklearn.metrics import classification_report,precision_score,recall_score,f1_score
from sklearn.metrics import make_scorer #从性能指标或损失函数中创建一个记分标准
from sklearn.ensemble import VotingClassifier #集成学习

from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score #轮廓系数

import statsmodels.api as sm #详情介绍：Introduction - statsmodels

#查看各性别人数
gender_data =source.groupby('Gender')['Customer'].count()
#数据转换为dataframe类型
gender_data=gender_data.to_frame()
gender_data

plt.figure(figsize=(8,5),dpi=80)
plt.pie(gender_data['Customer'],labels=gender_data.index,colors=["#1F6ED4","#B9EDF8"],autopct="%1.1f%%",shadow=False,startangle=30,pctdistance=0.6)
plt.axis("equal")
plt.legend(loc="best")
plt.title("用户画像——性别分布",fontsize=15)
plt.show()


#查看用户地域分布
loc_data=source.groupby(['Location Code','State'])['Customer'].count()
#转换数据类型
loc_data=loc_data.to_frame()
#重置索引方便后续处理数据
loc_data=loc_data.reset_index()
loc_data

#设置节点
nodes=[]
for i in range(2):
    values = loc_data.iloc[:,i].unique()
    for values in values:
        dic={}
        dic["name"]=values
        nodes.append(dic)
nodes


#定义边界和流量
linkes=[]
for i in loc_data.values:
    dic={}
    dic["source"]=i[0]
    dic["target"]=i[1]
    dic["value"]=i[2]
    linkes.append(dic)
linkes


pic = (Sankey().add("Customer",nodes,linkes,
                   linestyle_opt=opts.LineStyleOpts(opacity=0.3,curve=0.5,color="source"),
                    label_opts=opts.LabelOpts(position="right"),
                    node_gap=30).
       set_global_opts(title_opts=opts.TitleOpts(title="客户地域分布图"))
      )
pic.render(path="")

#查看用户教育情况分布
education_data=source.groupby('Education')['Customer'].count()
#转换数据类型
education_data=education_data.to_frame()
education_data


#绘图
plt.figure(figsize=(10,5),dpi=80)
rects=plt.bar(x=range(len(education_data.index)),height=education_data["Customer"],label="user_num",color='#1F6ED4')
#添加轴刻度
plt.xticks(range(len(education_data.index)),education_data.index,fontsize=12)
#添加轴标签
plt.xlabel("教育水平")
plt.ylabel("用户数")
#添加柱状数据
for rect in rects:
    height = rect.get_height()
    plt.text(rect.get_x()+rect.get_width()/2,height+10,str(height),ha="center")
    #添加其他标签
plt.legend(loc="best")
plt.title("用户教育水平分布",fontsize=15)
plt.show()


#划分收入区间
bins = [0, 10000, 30000, 50000, 70000,90000,max(source['Income'])+1]
#划分用户收入数据
income_data=pd.cut(source['Income'], bins, right=False)
#统计各收入区间用户人数
income_data=pd.value_counts(income_data)
income_data
#统计各收入区间用户人数
income_data=pd.value_counts(income_data)
#重置索引名称
income_data.index=['1万以下','1万-3万','3万-5万','5万-7万','7万-9万','9万以上']
#重置行名称
income_data.columns=['user_num']
income_data

#绘图
plt.figure(figsize=(10,5),dpi=80)
rects=plt.bar(range(len(income_data.index)),income_data["user_num"],label="user_num",color='#1F6ED4')
#设置x轴刻度
plt.xticks(range(len(income_data.index)),income_data.index,fontsize=10)
#设置轴标签
plt.xlabel("收入水平")
plt.ylabel("用户数")
#设置桩顶数据
for rect in rects:
    height=rect.get_height()
    plt.text(rect.get_x()+rect.get_width()/2,height+10,str(height),ha="center",)
#设置其他标签
plt.legend(loc="best")
plt.title("用户收入分布",fontsize=15)
plt.show()


linkes=[]
for i in vehicel_data.values:
    dic={}
    dic["source"]=i[0]
    dic["target"]=i[1]
    dic["value"]=i[2]
    linkes.append(dic)
linkes


#婚姻状况用户画像
marital_data=source.groupby('Marital Status')['Customer'].count()
#修改数据格式
marital_data=marital_data.to_frame()
#重置行名称
marital_data.columns=['user_num']

#绘图
plt.figure(figsize=(10,5),dpi=80)
rects=plt.bar(range(len(marital_data.index)),marital_data["user_num"],label="user_num",color='#1F6ED4')
#标注横坐标刻度
plt.xticks(range(len(marital_data.index)),marital_data.index)
#添加柱顶数据
for rect in rects:
    height = rect.get_height()
    plt.text(rect.get_x()+rect.get_width()/2,height+10,str(height),ha="center")
#标注轴标签
plt.xlabel("婚姻状态")
plt.ylabel("用户数")
#添加其他标签
plt.legend(loc="best")
plt.title("用户婚姻状态分布情况",fontsize=15)
plt.show()


#职业状态用户画像
employstatus_data=source.groupby('EmploymentStatus')['Customer'].count()
#修改数据格式
employstatus_data=employstatus_data.to_frame()
#重置行名称
employstatus_data.columns=['user_num']
employstatus_data

#绘图
plt.figure(figsize=(10,5),dpi=80)
rects=plt.bar(range(len(employstatus_data.index)),employstatus_data["user_num"],label="user_num",color='#1F6ED4')
#绘制横轴刻度
plt.xticks(range(len(employstatus_data.index)),employstatus_data.index)
#绘制柱顶数据
for rect in rects:
    height = rect.get_height()
    plt.text(rect.get_x()+rect.get_width()/2,height+10,str(height),ha="center")
#绘制轴标签
plt.xlabel("就业状态")
plt.ylabel("用户数")
#绘制其他标签
plt.legend(loc="best")
plt.title("用户就业状态分布",fontsize=15)
plt.show()


#保险类型
policy_data=source.groupby('Policy Type')['Customer'].count()
#修改数据格式
policy_data=policy_data.to_frame()
#重置行名称
policy_data.columns=['user_num']
policy_data

#绘图
plt.figure(figsize=(10,5),dpi=80)
rects=plt.bar(range(len(policy_data.index)),policy_data["user_num"],label="user_num",color='#1F6ED4')
#绘制横坐标刻度
plt.xticks(range(len(policy_data.index)),policy_data.index)
#绘制柱状图顶数据
for rect in rects:
    height = rect.get_height()
    plt.text(rect.get_x()+rect.get_width()/2,height+10,str(height),ha="center")
#绘制轴标签
plt.xlabel("保险类型")
plt.ylabel("用户数")
#绘制其他标签
plt.legend(loc="best")
plt.title("用户保险类型分布",fontsize=15)
plt.show()


#数据归一化处理
source["Response"]=source["Response"].apply(lambda x:0 if x =="No" else 1)
source.head()

#提取特征
charges = source.drop(["Response","Customer"],axis=1)
corrDf = charges.apply(lambda x: pd.factorize(x)[0])
corrDf.head()

#构造相关性矩阵
corrDf=corrDf.corr()
corrDf

plt.figure(figsize=(12,8))
ax = sns.heatmap(corr,xticklabels=corr.columns,yticklabels=corr.columns,
                linewidths=0.2,cmap = "YlGnBu",annot=True)
plt.title("Correlation between variables")
plt.show()


