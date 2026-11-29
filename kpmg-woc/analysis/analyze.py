from pathlib import Path
import json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/'data/woc_track_b_support.csv',keep_default_na=False)
assert len(df)==800 and df.Ticket_ID.nunique()==800
assert df.Fee_Waived.value_counts().to_dict()=={'N/A':687,'Yes':67,'No':46}
df['Customer_Satisfaction_Score']=pd.to_numeric(df.Customer_Satisfaction_Score,errors='coerce')
assert df.Customer_Satisfaction_Score.count()==562
channel=df.groupby('Channel').agg(Tickets=('Ticket_ID','size'),Mean_Resolution_Hours=('Resolution_Time_Hours','mean'),Median_Resolution_Hours=('Resolution_Time_Hours','median'),Mean_Satisfaction=('Customer_Satisfaction_Score','mean'),Satisfaction_Responses=('Customer_Satisfaction_Score','count')).reset_index()
channel.to_csv(ROOT/'data/channel_summary.csv',index=False)
topic=pd.crosstab(df.Topic,df.Fee_Waived).reindex(columns=['N/A','No','Yes'],fill_value=0)
topic.to_csv(ROOT/'data/topic_waiver_summary.csv')
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
fig,axs=plt.subplots(1,3,figsize=(17.5,6.5),gridspec_kw={'width_ratios':[1,1,1.3]});fig.patch.set_facecolor('white')
order=['Email','Instagram DM','Phone','Web Form'];c=channel.set_index('Channel').loc[order]
for ax,col,title,unit in [(axs[0],'Tickets','Support tickets by channel','Tickets'),(axs[1],'Mean_Resolution_Hours','Mean resolution by channel','Elapsed hours')]:
 vals=c[col];ax.barh(order,vals,color=['#1b5b72','#c5783e','#43846d','#7faea7']);ax.invert_yaxis();ax.set_title(title,fontweight='bold',loc='left',pad=16);ax.set_xlabel(unit);ax.spines['left'].set_visible(False)
 for i,v in enumerate(vals):ax.text(v+vals.max()*.025,i,f'{v:,.0f}' if col=='Tickets' else f'{v:.2f}',va='center',fontsize=10)
 ax.set_xlim(0,vals.max()*1.23)
topic=topic.loc[['Rental Availability','Class Registration','Gear Recommendation','Late Fee Dispute','Repair Status']]
left=[0]*len(topic)
for col,color in [('N/A','#1b5b72'),('No','#c5783e'),('Yes','#43846d')]:
 axs[2].barh(topic.index,topic[col],left=left,label='Not applicable' if col=='N/A' else col,color=color);left=[a+b for a,b in zip(left,topic[col])]
axs[2].invert_yaxis();axs[2].set_title('Topic volume and fee-waiver status',fontweight='bold',loc='left',pad=16);axs[2].set_xlabel('Tickets');axs[2].legend(title='Fee waived',loc='lower right',fontsize=9);axs[2].set_xlim(0,390)
for i,v in enumerate(topic.sum(axis=1)):axs[2].text(v+5,i,str(v),va='center',fontsize=10)
fig.suptitle('WOC Customer Support  Volume, Speed, and Consistency',x=.025,y=.98,ha='left',fontsize=20,fontweight='bold',color='#142c37')
fig.text(.025,.89,'800 tickets from January to June 2026. Email and Instagram account for 60.4% of contacts.',fontsize=12)
fig.text(.025,.025,'Reconstructed from the supplied CSV during final integration. This is not a Tableau export. Resolution time is not first-response time.',fontsize=10,color='#52666d')
fig.subplots_adjust(left=.085,right=.98,top=.78,bottom=.17,wspace=.8)
fig.savefig(ROOT/'lab2-tableau/WOC_Dashboard_Reconstructed.png',dpi=170)
plt.close(fig)
print(json.dumps({'tickets':len(df),'channel_total':int(channel.Tickets.sum()),'topic_total':int(topic.values.sum()),'satisfaction_n':int(df.Customer_Satisfaction_Score.count()),'mean_resolution_hours':df.Resolution_Time_Hours.mean()},indent=2))
