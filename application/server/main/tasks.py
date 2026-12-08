import sys, time, os

from eCorda_code.new_date import NewDate
from eCorda_code.last_date import lastDate, lastDate_update
from eCorda_code.load_all import extraction_all
from eCorda_code.create_csv_json import create_csv_json
from eCorda_code.s3 import upload_object
from eCorda_code.zip_create import zip_create
from application.server.main.logger import get_logger

logger = get_logger(__name__)

def create_task_eCorda() -> None:
    URL = os.getenv('ECORDA_API')
    extractionDate = NewDate('HORIZON', URL)
    logger.debug(f'extractionDate : {extractionDate}')
    LIST_DATA = [
        'calls',
        'correctionMechanism'
        'countries',
        'eit',
        'eurostatNuts',
        'extractionDate',
        'legalEntities',
        'legalEntitiesDepartments',
        'legalEntitiesLinks',
        'projects',
        'projects/cascadingProjects',
        'projects/datasets'
        'projects/euroSciVocTaxonomy',
        'projects/hrpResult',
        'projects/innovationRadar',
        'projects/participants',
        'projects/participants/cascadingParticipants',
        'projects/participants/departments',
        'projects/payments',
        'projects/principalInvestigators',
        'projects/projectCrFstpBeneficiaries'
        'projects/projectCrFstpSubCalls'
        'projects/projectPrSummaPayments'
        'projects/reporting/formC',
        'projects/reporting/iprs',
        'projects/reporting/publications',
        'proposals',
        'proposals/applicants',
        'proposals/applicants/cascadingApplicants'
        'proposals/applicants/departments',
        'proposals/cascadingProposals'
        'proposals/eicFundPortfolio'
        'proposals/keywords',
        'topicLbDivisions',
        'topicMetadata'
        'topics',
        'typeOfActions',
        'typeOfActionsAttributes',
    ]

    extraction_all('HORIZON', LIST_DATA, URL)
    create_csv_json('HORIZON', LIST_DATA)

    filename_prefix = 'HE_'
    extension_liste = ['.csv', '.json']
    for ext in extension_liste:
        zip_filename    = f'{filename_prefix}{extractionDate}{ext}.zip'
        latest_filename = f'{filename_prefix}latest{ext}.zip'
        
        zip_create(zip_filename, ext)
        os.system(f'cp {zip_filename} {latest_filename}')


        upload_object(os.getenv('OS_CONTAINER'), zip_filename)
        upload_object(os.getenv('OS_CONTAINER'), latest_filename)
