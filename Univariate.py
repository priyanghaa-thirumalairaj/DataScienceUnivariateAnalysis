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
                
        
    