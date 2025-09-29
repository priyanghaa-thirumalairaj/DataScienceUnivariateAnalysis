class univariate():
    def quanQualSplit(dataset):
        quan=[]
        qual=[]
        for columnName in dataset.columns:
            if(dataset[columnName].dtype=='O'):
                qual.append(columnName)
            else:
                quan.append(columnName)
        return quan,qual

    def outliersSplit(descriptive):
        LowOutliers=[]
        HighOutliers=[]
        for columnName in descriptive.columns:
            if(descriptive[columnName]["min"]<descriptive[columnName]["Lesser"]):
                LowOutliers.append(columnName)
            if(descriptive[columnName]["max"]>descriptive[columnName]["Greater"]):
                HighOutliers.append(columnName)
        return LowOutliers,HighOutliers

    def univariateTable(quan,dataset,descriptive):
        for column in quan:
            descriptive.loc['Mean',column]=dataset[column].mean()
            descriptive.loc['Median',column]=dataset[column].median()
            descriptive.loc['Mode',column]=dataset[column].mode()[0]
            descriptive.loc['Q1:25%',column]=dataset.describe()[column]['25%']
            descriptive.loc['Q2:50%',column]=dataset.describe()[column]['50%']
            descriptive.loc['Q3:75%',column]=dataset.describe()[column]['75%']
            descriptive.loc['Q4:100%',column]=dataset.describe()[column]['max']
            descriptive.loc['IQR',column]=descriptive[column]['Q3:75%'] - descriptive[column]['Q1:25%']
            descriptive.loc['1.5Rule',column]=(1.5)*descriptive[column]['IQR']
            descriptive.loc['Lesser',column]=descriptive[column]['Q1:25%'] - descriptive[column]['1.5Rule']
            descriptive.loc['Greater',column]= descriptive[column]['Q3:75%'] + descriptive[column]['1.5Rule']
            descriptive.loc['min',column]=dataset[column].min()
            descriptive.loc['max',column]=dataset[column].max()
            descriptive.loc['skewness',column]=dataset[column].skew()
            descriptive.loc['kurtosis',column]=dataset[column].kurtosis()
            descriptive.loc['skew',column]='Normal' if descriptive[column]['skewness'] == 0 else 'RightSkew' if descriptive[column]['skewness'] > 0 else 'LeftSkew'
            descriptive.loc['kurtic',column]='MesoKurtic' if descriptive[column]['kurtosis'] == 3 else 'LeptoKurtic' if descriptive[column]['kurtosis'] > 3 else 'PlayKurtic'
        return descriptive   

    def frequencyTable(dataset,columnName,frequencyTable):
        frequencyTable['UniqueValues']=dataset[columnName].value_counts().index
        frequencyTable['Frequency']=dataset[columnName].value_counts().values
        frequencyTable['RelativeFrequency']=(frequencyTable['Frequency']/len(dataset))
        frequencyTable['CumulativeFrequency']=frequencyTable['RelativeFrequency'].cumsum()
        return frequencyTable
                
        
    