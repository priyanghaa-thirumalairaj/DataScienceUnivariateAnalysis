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
            descriptive.loc['variance',column]=dataset[column].var()
            descriptive.loc['SD',column]=dataset[column].std()
        return descriptive   

    def frequencyTable(dataset,columnName,frequencyTable):
        frequencyTable['UniqueValues']=dataset[columnName].value_counts().index
        frequencyTable['Frequency']=dataset[columnName].value_counts().values
        frequencyTable['RelativeFrequency']=(frequencyTable['Frequency']/len(dataset))
        frequencyTable['CumulativeFrequency']=frequencyTable['RelativeFrequency'].cumsum()
        return frequencyTable

    def get_pdf_probability(dataset,startRange,endRange):
        from matplotlib import pyplot
        from scipy.stats import norm
        import seaborn as sns
        ax=sns.distplot(dataset,kde=True,kde_kws={'color':'blue'},color='green')
        pyplot.axvline(startRange,color='Red')
        pyplot.axvline(endRange,color='Red')

        sample=dataset
        sample_mean=dataset.mean()
        sample_std=dataset.std()
        print('Mean=%.3f, Std_Deviation=%.3f '% (sample_mean,sample_std))

        dist=norm(sample_mean,sample_std)

        values=[value for value in range(startRange,endRange)]
        probabilities=[dist.pdf(value) for value in values]
        prob=sum(probabilities)
        print("PDF value is ",prob)
        return prob

    def snd(dataset):
        import seaborn as sns
        sample_mean=dataset.mean()
        sample_std=dataset.std()
        values = [i for i in dataset]
        zscore = [((j-sample_mean)/sample_std) for j in values]
        return zscore     
                
        
    